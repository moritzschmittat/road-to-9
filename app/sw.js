/* Road to 9: shows the optional study reminder, nothing else. It stores nothing and never touches how pages load. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => {
  let m = {}; try { m = e.data ? e.data.json() : {}; } catch (x) {}
  e.waitUntil(self.registration.showNotification(m.title || 'Your plan for today is ready', {body: m.body || '', icon: '/icon-192.png', tag: 'road-to-9'}));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil(self.clients.matchAll({type: 'window', includeUncontrolled: true}).then(ws => {
    const w = ws.find(x => new URL(x.url).pathname.startsWith('/app/'));   // already open: bring it forward, keep the session as it is
    return w ? w.focus() : self.clients.openWindow('/app/#study');
  }));
});
