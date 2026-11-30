#!/usr/bin/env python3
"""Build the CDL Study Kit page -- one template, two builds.

Usage:  python3 -I build.py [INPUT_DIR] [--target artifact|github|both] [--out DIR]

Reads every INPUT_DIR/bank-<key>.json and its matching guide-<key>.md,
renders the guides to HTML, and writes (default: both targets):

  DIR/artifact/index.html   claude.ai build: one self-contained file; progress is
                            kept on the device AND synced to the viewer's Claude
                            account (db + user capabilities). No service worker,
                            no manifest.
  DIR/github/               GitHub Pages build (lives under a sub-path, so every
                            path is relative): index.html, manifest.webmanifest,
                            sw.js (offline cache, name stamped from a hash of the
                            shell files), icons/. Progress stays on the device;
                            no claude.ai code at all.

DIR defaults to <this folder>/dist. New bank/guide pairs are picked up
automatically -- no code change needed.
"""
import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
DEFAULT_IN = HERE.parent  # the source/ folder holds bank-*.json + guide-*.md
TEMPLATE = HERE / "template.html"

# Tests in the order they are taken; anything unknown sorts after, alphabetically.
PREFERRED_ORDER = ["gk", "ab", "cv", "hm", "tk", "dt", "pv", "sb"]
SHORT_NAMES = {"gk": "General Knowledge", "ab": "Air Brakes", "cv": "Combination",
               "hm": "Hazmat", "tk": "Tanker", "dt": "Doubles/Triples",
               "pv": "Passenger", "sb": "School Bus"}


def warn(msg):
    print("WARNING: " + msg, file=sys.stderr)


def sort_key(key):
    return (PREFERRED_ORDER.index(key), "") if key in PREFERRED_ORDER else (len(PREFERRED_ORDER), key)


def render_guide(md_text):
    html = markdown.markdown(
        md_text,
        extensions=["attr_list", "tables", "sane_lists", "fenced_code"],
        output_format="html",
    )
    return html


def load_bank(path):
    key = path.stem[len("bank-"):]
    data = json.loads(path.read_text(encoding="utf-8"))
    topics = data.get("topics") or []
    topic_ids = {t["id"] for t in topics}
    questions, dropped_fail, dropped_bad = [], 0, 0
    seen_ids = set()
    for q in data.get("questions") or []:
        qid = q.get("id", "?")
        if str(q.get("audit", "")).strip().lower() == "fail":
            dropped_fail += 1
            continue
        choices = q.get("choices") or []
        ans = q.get("answer")
        problems = []
        if not q.get("q"):
            problems.append("no question text")
        if len(choices) < 2:
            problems.append("fewer than 2 choices")
        if not isinstance(ans, int) or not (0 <= ans < len(choices)):
            problems.append("answer index %r out of range" % (ans,))
        if q.get("topic") not in topic_ids:
            problems.append("unknown topic %r" % q.get("topic"))
        if qid in seen_ids:
            problems.append("duplicate id")
        if problems:
            warn("%s: skipped question %s (%s)" % (path.name, qid, "; ".join(problems)))
            dropped_bad += 1
            continue
        seen_ids.add(qid)
        # Ship only what the page needs; the audit label never reaches the page.
        questions.append({
            "id": qid, "topic": q["topic"], "ref": q.get("ref", ""),
            "q": q["q"], "choices": choices, "answer": ans,
            "why": q.get("why", ""), "quote": q.get("quote", ""),
        })
    total = len(questions)
    exam_len = int(data.get("examLength") or total or 0)
    test = {
        "key": key,
        "test": data.get("test", key),
        "title": data.get("title") or key.upper(),
        "short": SHORT_NAMES.get(key) or data.get("title") or key.upper(),
        "passPct": int(data.get("passPct") or 80),
        "examLength": exam_len,
        "topics": [{"id": t["id"], "name": t.get("name", t["id"]), "refs": t.get("refs", "")} for t in topics],
        "questions": questions,
        "guideHtml": "",
    }
    print("  %s: %d questions shown (%d audit-fail hidden, %d invalid skipped), %d topics"
          % (path.name, total, dropped_fail, dropped_bad, len(topics)))
    return test


THEME = "#1d5a85"     # the page's --accent (light mode)
PAPER = "#f5f3ee"     # the page's --bg (light mode)

GITHUB_HEAD = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="icons/apple-touch-icon.png">
<meta name="theme-color" content="%s">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="CDL Study">""" % THEME

ICONS = [  # (file, size, kind)
    ("icons/icon-192.png", 192, "any"),
    ("icons/icon-512.png", 512, "any"),
    ("icons/icon-maskable-512.png", 512, "maskable"),
    ("icons/apple-touch-icon.png", 180, "apple"),
]

SW_TEMPLATE = """/* CDL Study Kit offline cache. build.py stamps CACHE from a hash of the files below,
   so every deploy with changed content installs a fresh cache and deletes the old one. */
'use strict';
var CACHE = 'cdl-study-kit-__HASH__';
var SHELL = __SHELL__;

self.addEventListener('install', function(event){
  event.waitUntil(caches.open(CACHE).then(function(c){ return c.addAll(SHELL); }).then(function(){ return self.skipWaiting(); }));
});

self.addEventListener('activate', function(event){
  event.waitUntil(caches.keys().then(function(names){
    return Promise.all(names.filter(function(n){ return n.indexOf('cdl-study-kit-') === 0 && n !== CACHE; })
                            .map(function(n){ return caches.delete(n); }));
  }).then(function(){ return self.clients.claim(); }));
});

/* Cache first (works offline, opens instantly), then refresh the cached copy in the background. */
self.addEventListener('fetch', function(event){
  var req = event.request;
  if(req.method !== 'GET') return;
  var url = new URL(req.url);
  if(url.origin !== self.location.origin || url.pathname.indexOf(new URL('./', self.location).pathname) !== 0) return;
  var key = req.mode === 'navigate' ? new URL('./index.html', self.location).href : req;
  event.respondWith(caches.open(CACHE).then(function(cache){
    return cache.match(key, {ignoreSearch: true}).then(function(hit){
      var refresh = fetch(req).then(function(res){
        if(res && res.ok && res.type === 'basic') return cache.put(key, res.clone()).then(function(){ return res; });
        return res;
      });
      if(hit){ event.waitUntil(refresh.catch(function(){})); return hit; }
      return refresh;
    });
  }));
});
"""


def make_icon(size, kind):
    """A bold white "CDL" over a short road line, on the page's blue."""
    from PIL import Image, ImageDraw, ImageFont
    scale = 4  # draw big, shrink down for smooth edges
    S = size * scale
    if kind == "any":
        img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=THEME)
        content = 0.80      # share of the width the mark may use
    else:                   # maskable / apple: full bleed, mark inside the safe zone
        img = Image.new("RGBA", (S, S), THEME)
        d = ImageDraw.Draw(img)
        content = 0.62 if kind == "maskable" else 0.74
    font_path = None
    for cand in ("/usr/share/fonts/opentype/inter/Inter-Black.otf",
                 "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if Path(cand).exists():
            font_path = cand
            break
    target_w = S * content * 0.86
    fs = int(S * 0.4)
    font = ImageFont.truetype(font_path, fs) if font_path else ImageFont.load_default()
    if font_path:
        while True:
            l, t, r, b = d.textbbox((0, 0), "CDL", font=font)
            if r - l <= target_w or fs < 8:
                break
            fs -= max(1, fs // 40)
            font = ImageFont.truetype(font_path, fs)
    l, t, r, b = d.textbbox((0, 0), "CDL", font=font)
    tw, th = r - l, b - t
    road_h = max(2, int(S * 0.035))
    gap = int(S * 0.07)
    block_h = th + gap + road_h
    x = (S - tw) / 2 - l
    y = (S - block_h) / 2 - t
    d.text((x, y), "CDL", font=font, fill="white")
    # road: a solid line with a dashed centre stripe feel -- three dashes
    ry = int((S - block_h) / 2 + th + gap)
    rw = tw
    rx0 = (S - rw) / 2
    dash_n, dash_gap = 3, rw * 0.08
    dash_w = (rw - dash_gap * (dash_n - 1)) / dash_n
    for i in range(dash_n):
        x0 = rx0 + i * (dash_w + dash_gap)
        d.rounded_rectangle([x0, ry, x0 + dash_w, ry + road_h], radius=road_h // 2, fill=(255, 255, 255, 230))
    img = img.resize((size, size), Image.LANCZOS)
    if kind == "apple":
        img = img.convert("RGB")   # iOS wants no transparency
    return img


def build_page(tests, target):
    payload = {"built": datetime.date.today().isoformat(), "tests": tests}
    blob = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    # "<" only ever appears inside JSON strings, so < is a safe, valid escape
    # that stops the data from closing its <script> tag early.
    blob = blob.replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8")
    for marker in ("/*@sync-begin*/", "/*@sync-end*/", "/*@sw-begin*/", "/*@sw-end*/", "<!--@HEAD-->", "__TARGET__", "__DATA__"):
        if page.count(marker) != 1:
            raise SystemExit("ERROR: template.html must contain %s exactly once" % marker)
    drop = ("/*@sw-begin*/", "/*@sw-end*/") if target == "artifact" else ("/*@sync-begin*/", "/*@sync-end*/")
    a, b = page.index(drop[0]), page.index(drop[1]) + len(drop[1])
    page = page[:a] + page[b:]
    page = page.replace("/*@sync-begin*/", "").replace("/*@sync-end*/", "").replace("/*@sw-begin*/", "").replace("/*@sw-end*/", "")
    page = page.replace("<!--@HEAD-->", GITHUB_HEAD if target == "github" else "")
    page = page.replace("__TARGET__", target)
    page = page.replace("__DATA__", blob)  # last, so the data can never be mistaken for a marker
    if re.search(r'\ssrc\s*=\s*["\']https?://', page):
        warn("page loads an external file (src=http...) -- it should be fully self-contained")
    code = page[:page.index('<script type="application/json"')] + page[page.index("</script>", page.index('id="cdl-data"')):]
    if target == "github" and ("claude.use" in code or "window.claude" in code):
        raise SystemExit("ERROR: GitHub build still contains claude.ai sync code")
    if target == "artifact" and ("serviceWorker" in code or "manifest" in code):
        raise SystemExit("ERROR: claude.ai build contains service worker / manifest code")
    return page


def write_artifact(tests, out_dir):
    page = build_page(tests, "artifact")
    out = out_dir / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print("Wrote %s (%.1f KB)" % (out, len(page.encode("utf-8")) / 1024))


def write_github(tests, out_dir):
    page = build_page(tests, "github")
    (out_dir / "icons").mkdir(parents=True, exist_ok=True)
    files = {"index.html": page.encode("utf-8")}
    manifest = {
        "name": "CDL Study Kit",
        "short_name": "CDL Study",
        "description": "Practice questions, mock tests and a plain-English guide for the Virginia CDL tests.",
        "start_url": "./",
        "scope": "./",
        "id": "./",
        "display": "standalone",
        "orientation": "portrait",
        "background_color": PAPER,
        "theme_color": THEME,
        "icons": [
            {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    files["manifest.webmanifest"] = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    import io
    for name, size, kind in ICONS:
        buf = io.BytesIO()
        make_icon(size, kind).save(buf, "PNG", optimize=True)
        files[name] = buf.getvalue()
    shell = ["./", "index.html", "manifest.webmanifest"] + [n for n, _, _ in ICONS]
    h = hashlib.sha256()
    for name in sorted(files):
        h.update(name.encode() + b"\0" + files[name])
    version = h.hexdigest()[:12]
    sw = SW_TEMPLATE.replace("__HASH__", version).replace("__SHELL__", json.dumps(shell))
    files["sw.js"] = sw.encode("utf-8")
    for name, data in files.items():
        p = out_dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    print("Wrote %s/ (index.html %.1f KB, manifest, sw.js cache cdl-study-kit-%s, %d icons)"
          % (out_dir, len(files["index.html"]) / 1024, version, len(ICONS)))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input_dir", nargs="?", default=str(DEFAULT_IN))
    ap.add_argument("--target", choices=["artifact", "github", "both"], default="both")
    ap.add_argument("--out", default=str(HERE / "dist"), help="output folder (gets artifact/ and github/ inside)")
    args = ap.parse_args(argv)

    in_dir = Path(args.input_dir)
    banks = sorted(in_dir.glob("bank-*.json"), key=lambda p: sort_key(p.stem[len("bank-"):]))
    if not banks:
        print("ERROR: no bank-*.json files found in %s" % in_dir, file=sys.stderr)
        return 1

    print("Building from %s" % in_dir)
    tests = []
    for bp in banks:
        try:
            t = load_bank(bp)
        except (ValueError, KeyError, TypeError) as e:
            warn("%s could not be read (%s) -- left out" % (bp.name, e))
            continue
        gp = in_dir / ("guide-%s.md" % t["key"])
        if gp.exists():
            t["guideHtml"] = render_guide(gp.read_text(encoding="utf-8"))
            ids = set(re.findall(r'\sid="([^"]+)"', t["guideHtml"]))
            missing = [tp["id"] for tp in t["topics"] if tp["id"] not in ids]
            if missing:
                warn("%s has no heading anchor for topic(s): %s" % (gp.name, ", ".join(missing)))
        else:
            warn("no %s -- the Study tab will say the guide isn't written yet" % gp.name)
        tests.append(t)

    if not tests:
        print("ERROR: no usable banks", file=sys.stderr)
        return 1

    out = Path(args.out)
    if args.target in ("artifact", "both"):
        write_artifact(tests, out / "artifact")
    if args.target in ("github", "both"):
        write_github(tests, out / "github")
    return 0


if __name__ == "__main__":
    sys.exit(main())
