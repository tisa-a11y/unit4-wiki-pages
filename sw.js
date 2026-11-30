/* Unit 4 Wiki & Interactive Plans — Silent Network-First Service Worker (Zero UI Prompts) */
const CACHE_NAME = "unit4-wiki-shell-v1";

self.addEventListener("install", function () {
  self.skipWaiting();
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(
        keys.map(function (k) {
          return k !== CACHE_NAME ? caches.delete(k) : Promise.resolve();
        })
      );
    }).then(function () {
      return self.clients.claim();
    })
  );
});

self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (!req || req.method !== "GET") return;
  var url;
  try { url = new URL(req.url); } catch (_) { return; }
  // Never intercept Mac mini live Tailnet/Funnel APIs; always fetch fresh
  if (url.hostname.indexOf("tailcf4007.ts.net") >= 0 || url.pathname.indexOf("/api/unit4/") >= 0) return;
  if (url.origin !== self.location.origin) return;

  event.respondWith(
    fetch(req)
      .then(function (resp) {
        if (resp && resp.status === 200 && resp.type === "basic") {
          var clone = resp.clone();
          caches.open(CACHE_NAME).then(function (c) { c.put(req, clone); }).catch(function () {});
        }
        return resp;
      })
      .catch(function () {
        return caches.match(req);
      })
  );
});
