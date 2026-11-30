/* CDL Study Kit offline cache. build.py stamps CACHE from a hash of the files below,
   so every deploy with changed content installs a fresh cache and deletes the old one. */
'use strict';
var CACHE = 'cdl-study-kit-9784d3a41c95';
var SHELL = ["./", "index.html", "manifest.webmanifest", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-512.png", "icons/apple-touch-icon.png"];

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
