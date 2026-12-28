{% load static %}// Service worker: muestra la página "Sin conexión" cuando no hay internet.
const CACHE = 'copeba-offline-v1';
const OFFLINE = '/sin-conexion/';
self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll([OFFLINE, '{% static "core/img/logo.png" %}'])));
  self.skipWaiting();
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', (e) => {
  const r = e.request;
  if (r.mode === 'navigate') {
    e.respondWith(fetch(r).catch(() => caches.match(OFFLINE)));
  } else if (r.destination === 'image') {
    e.respondWith(fetch(r).catch(() => caches.match(r)));
  }
});
