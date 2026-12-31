/* Homepage pictures that play. Each one is recorded from the real app (tools/shots/animshots.js, animpack.py): img/a/<name>.webp holds the
   first picture and every patch that changes, img/a/<name>.json says when. A canvas on top of the still picture plays them; the still is
   the last frame, so without this script, with "less motion" switched on or when a file doesn't load, the whole picture simply stands there.
   html[data-anim="loop"]: starts again after a rest. Default: plays once when it comes into view, then "Play again". */
(function () {
  var root = document.documentElement, pics = [].slice.call(document.querySelectorAll('.pic[data-anim]'));
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!pics.length || still || !('IntersectionObserver' in window) || !window.fetch || (navigator.connection && navigator.connection.saveData)) return;
  var phone = matchMedia('(max-width:640px)'), REST = 3200, REACH = 560;
  var ICON = {
    play: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.500 12a7.500 7.500 0 1 0 2.400-5.500M4.500 4v4h4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    pause: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8.500 6v12M15.500 6v12" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round"/></svg>',
    go: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.500v13l10.500-6.500z" fill="currentColor"/></svg>'
  };
  var out = function (p) { return 1 - Math.pow(1 - p, 3); };
  var inout = function (p) { return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; };
  var loops = function () { return root.dataset.anim === 'loop'; };

  function make(box) {
    var A = {box: box, state: 'idle', t: 0, near: false, token: 0};
    var delay = +(box.dataset.delay || 0);
    var cv, cx, base, bx, img, J, next, live, dot, raf = 0, last = 0, holdT = 0;
    var group = box.closest('.trio');                       // three pictures that play together share one button
    var lead = !group || group.querySelector('.pic') === box;
    var btn = null;
    if (lead) {
      btn = document.createElement('button'); btn.type = 'button'; btn.className = 'apl';
      (group || box).insertAdjacentElement('afterend', btn);
      btn.onclick = function () { var all = group ? pics.filter(function (p) { return group.contains(p); }) : [box];
        var play = A.state !== 'play' && !A.rest; all.forEach(function (p) { p.__a.toggle(play); }); };
    }
    function face() {
      if (!btn) return; var s = A.state === 'play' || A.rest ? 'pause' : A.state === 'pause' ? 'go' : 'play';
      btn.innerHTML = ICON[s] + '<span>' + (s === 'pause' ? 'Pause' : s === 'go' ? 'Carry on' : 'Play again') + '</span>';
      btn.hidden = A.state === 'idle' || A.state === 'ready';
    }
    face();
    var name = function () { return (phone.matches && box.dataset.m ? 'm-' : 'h-') + box.dataset.anim + '-' + (root.dataset.mode === 'day' ? 'day' : 'night'); };

    A.prepare = function () {
      if (A.state !== 'idle' || !box.offsetWidth) return; A.state = 'load';
      var my = ++A.token, n = name(), im = new Image();
      im.src = '/img/a/' + n + '.webp';
      Promise.all([fetch('/img/a/' + n + '.json').then(function (r) { if (!r.ok) throw 0; return r.json(); }), im.decode()]).then(function (r) {
        if (my !== A.token) return;
        J = r[0]; img = im;
        cv = document.createElement('canvas'); cv.className = 'acv'; cv.setAttribute('aria-hidden', 'true'); cv.width = J.w; cv.height = J.h; cx = cv.getContext('2d');
        base = document.createElement('canvas'); base.width = J.w; base.height = J.h; bx = base.getContext('2d');
        dot = document.createElement('i'); dot.className = 'adot'; dot.setAttribute('aria-hidden', 'true');
        first(); box.appendChild(cv); if (J.dot.length) box.appendChild(dot);
        A.state = 'ready'; check();
      }).catch(function () { if (my === A.token) A.state = 'off'; });
    };
    function first() { A.t = -delay - 450; next = 0; live = []; bx.drawImage(img, 0, 0, J.w, J.h, 0, 0, J.w, J.h); cx.drawImage(base, 0, 0); cv.style.opacity = 1; dot.style.opacity = 0; }

    A.start = function () { if (A.state !== 'ready') return; A.state = 'play'; last = 0; face(); tick(); };
    A.toggle = function (play) {
      clearTimeout(holdT); A.rest = false;
      if (!play && A.state === 'done') { A.wait = false; face(); return; }
      if (!play && A.state === 'play') { A.state = 'pause'; cancelAnimationFrame(raf); face(); return; }
      if (play && A.state === 'pause') { A.state = 'play'; last = 0; face(); tick(); return; }
      if (play && A.state === 'done') { first(); A.state = 'play'; last = 0; face(); tick(); }
    };
    A.reset = function () { A.token++; A.rest = A.wait = false; clearTimeout(holdT); cancelAnimationFrame(raf); if (cv) { cv.remove(); dot.remove(); cv = null; } var was = A.state; A.state = 'idle'; face();
      // a change of theme or size: what was already played stays a still picture
      if (was === 'done' && !loops()) A.over = true; else if (A.near) A.prepare(); };

    function put(c, o, p) {
      var sx = o[3], sy = o[4], x = o[5], y = o[6], w = o[7], h = o[8];
      if (o[2] === 2) { w = Math.max(1, Math.round(w * inout(p))); c.drawImage(img, sx, sy, w, h, x, y, w, h); return; }
      if (o[2] === 3) { var k = .3 + .7 * (1 + 2.2 * Math.pow(p - 1, 3) + 1.2 * Math.pow(p - 1, 2)); c.globalAlpha = Math.min(1, p * 2.5); c.drawImage(img, sx, sy, w, h, x + w * (1 - k) / 2, y + h * (1 - k) / 2, w * k, h * k); c.globalAlpha = 1; return; }
      if (o[2] === 4) { c.globalAlpha = out(p); c.drawImage(img, sx, sy, w, h, x, y + 34 * (1 - out(p)), w, h); c.globalAlpha = 1; return; }
      c.globalAlpha = p; c.drawImage(img, sx, sy, w, h, x, y, w, h); c.globalAlpha = 1;
    }
    function finger() {
      var D = J.dot; if (!D.length) return; var i = 0; while (i < D.length && D[i][0] < A.t) i++;
      var to = D[Math.min(i, D.length - 1)], from = i ? D[i - 1] : [0, .5, 1.02], x = to[1], y = to[2], show = 0, press = 0;
      if (i < D.length) { var s = to[0] - REACH, p = inout(Math.max(0, Math.min(1, (A.t - s) / REACH))); x = from[1] + (to[1] - from[1]) * p; y = from[2] + (to[2] - from[2]) * p;
        show = i ? 1 : Math.max(0, Math.min(1, (A.t - s) / 200)); }
      if (i) { var g = A.t - D[i - 1][0]; press = g < 300 ? Math.sin(Math.PI * Math.min(1, g / 300)) : 0; if (i >= D.length) show = Math.max(0, 1 - Math.max(0, g - 420) / 300); 
        else if (to[0] - D[i - 1][0] > 1500) show = Math.max(Math.max(0, 1 - Math.max(0, g - 420) / 300), Math.max(0, Math.min(1, (A.t - to[0] + REACH) / 200))); }
      dot.style.opacity = show; dot.style.left = x * 100 + '%'; dot.style.top = y * 100 + '%'; dot.style.transform = 'translate(-50%,-50%) scale(' + (1 - .3 * press) + ')'; dot.style.setProperty('--p', press);
    }
    function tick(now) {
      if (A.state !== 'play') return;
      if (now) { if (last && A.shown()) A.t += Math.min(60, now - last); last = now; }
      var redraw = false;
      while (next < J.ops.length && J.ops[next][0] <= A.t) { live.push(J.ops[next++]); }
      if (live.length) {
        live = live.filter(function (o) { if (A.t >= o[0] + o[1]) { bx.drawImage(img, o[3], o[4], o[7], o[8], o[5], o[6], o[7], o[8]); redraw = true; return false; } return true; });
        cx.drawImage(base, 0, 0);
        live.forEach(function (o) { put(cx, o, Math.max(0, (A.t - o[0]) / o[1])); });
      }
      finger();
      if (next >= J.ops.length && !live.length && A.t > J.end + 700) return end();
      raf = requestAnimationFrame(tick);
    }
    function end() {
      cv.style.opacity = 0;                                // the still picture underneath is the same as the last frame
      A.state = 'done'; A.rest = loops(); face();
      if (!loops()) return;
      var all = group ? pics.filter(function (p) { return group.contains(p) && p.offsetWidth; }) : [box];
      if (all.every(function (p) { return p.__a.state === 'done'; })) holdT = setTimeout(function () { all.forEach(function (p) { var a = p.__a; if (!a.rest) return; if (a.shown()) a.toggle(true); else a.wait = true; }); }, REST);
    }
    A.view = function (near) { A.near = near; if (near && !A.over) A.prepare(); };
    A.shown = function () { var r = box.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; };
    // ready to play: enough of the picture on the screen, and the place where it starts (the first tap, or the first change) as well
    A.look = function () {
      if (A.wait) { if (A.shown()) { A.wait = false; A.toggle(true); } return; }
      if (A.state !== 'ready') return;
      var r = box.getBoundingClientRect(), H = innerHeight, seen = Math.min(r.bottom, H) - Math.max(r.top, 0);
      var y = r.top + r.height * (J.dot.length ? J.dot[0][2] : J.ops[0][6] / J.h);
      if (seen >= Math.min(r.height * .6, H * .55) && y > 0 && y < H - 40) A.start();
    };
    box.__a = A; return A;
  }
  pics.forEach(make);
  // load a screen ahead, play when it can be seen
  var near = new IntersectionObserver(function (es) { es.forEach(function (e) { e.target.__a.view(e.isIntersecting); }); }, {rootMargin: '90% 0px'}), due = 0;
  function check() { due = 0; pics.forEach(function (p) { p.__a.look(); }); }
  var soon = function () { if (!due) due = requestAnimationFrame(check); };
  addEventListener('scroll', soon, {passive: true}); addEventListener('resize', soon);
  var go = function () { pics.forEach(function (p) { near.observe(p); }); };
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
  var again = function () { pics.forEach(function (p) { p.__a.reset(); }); };
  new MutationObserver(again).observe(root, {attributes: true, attributeFilter: ['data-mode']});
  phone.addEventListener && phone.addEventListener('change', again);
  window.r9anim = {again: function () { pics.forEach(function (p) { var a = p.__a; a.over = false; a.reset(); }); }};
})();
