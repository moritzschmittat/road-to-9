/* Soft-launch card on the homepage, filled from the public table site_stats (supabase/016): one row per day,
   written each night with the privacy floors already applied. Totals only. If the database doesn't answer, only the
   sentence shows. */
(function () {
  var card = document.getElementById('launch');
  if (!card || !window.fetch) return;
  var url = card.dataset.url, key = card.dataset.key;
  var get = function () { return fetch(url + '/rest/v1/site_stats?select=day,active,subjects,hours,hours_exact,week_hours&day=gte.2026-12-01&order=day.asc',
      {headers: {apikey: key}})
    .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }); };
  var load = get();
  // a tab left open overnight: when it's looked at again after midnight and there are newer figures, load the page again
  var day = function () { return new Date().toISOString().slice(0, 10); }, seen = day(), asking = false;
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState !== 'visible' || day() === seen || asking) return; asking = true;
    Promise.all([load, get()]).then(function (r) { asking = false; var a = r[0], b = r[1]; if (!b || !b.length) return;
      if (!a || !a.length || b[b.length - 1].day > a[a.length - 1].day) location.reload(); });
  });
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var fmt = function (iso) { var p = iso.split('-'); return +p[2] + ' ' + MON[+p[1] - 1]; };
  var NS = 'http://www.w3.org/2000/svg';
  var el = function (tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };

  // the figures count up and the line draws itself once, when the card comes into view; not with "less motion" switched on
  var grow = !(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) && 'IntersectionObserver' in window, counts = [];
  if (grow) {
    card.classList.add('grow');
    load.then(function () { setTimeout(function () {
      var o = new IntersectionObserver(function (es) {
        if (!es[0].isIntersecting) return; o.disconnect();
        card.classList.add('on'); setTimeout(function () { card.classList.remove('grow', 'on'); }, 3200);
        var t0 = performance.now() + 350, D = 1300;
        (function f(now) {
          var p = Math.max(0, Math.min(1, (now - t0) / D)), e = 1 - Math.pow(1 - p, 3);
          counts.forEach(function (c) { c.dd.textContent = Math.round(c.v * e).toLocaleString('en-GB') + (p === 1 ? c.plus : ''); });
          if (p < 1) requestAnimationFrame(f);
        })(performance.now());
      }, {threshold: .5}); o.observe(card);
    }, 0); });
  }

  load.then(function (all) {
    var s = all && all.length ? all[all.length - 1] : null;
    if (!s || !s.active) return;
    card.querySelectorAll('[data-k]').forEach(function (d) {
      var v = s[d.dataset.k]; if (v == null) return;
      // hours are rounded down to a multiple of 10 until 10 students are studying: shown as "50+"
      var dd = d.querySelector('dd'), plus = d.dataset.k === 'hours' && !s.hours_exact ? '+' : '';
      d.hidden = false; dd.textContent = Number(v).toLocaleString('en-GB') + plus;
      if (grow) { dd.style.minWidth = dd.offsetWidth + 'px'; counts.push({dd: dd, v: Number(v), plus: plus}); dd.textContent = '0'; }
    });
    card.querySelector('.lstats').hidden = false;
  });

  load.then(function (all) {
    if (!all || all.length < 7) return;   // a week at least, or a chart says nothing
    var rows = all.map(function (r) { return {d: r.day, active: r.active, hours: r.hours_exact ? r.hours : null}; });
    var fig = card.querySelector('.lgrowth');
    // hours per day only from days with 10+ students studying (exact figures)
    var hrows = rows.filter(function (r) { return r.hours != null; });
    var VIEWS = {
      active: {rows: rows, k: 'active', name: 'Studying', cls: 's2', cap: 'Students studying since 1 December', sub: 'a session in the last 14 days, updated every night'},
      hours: {rows: hrows, k: 'hours', name: 'Hours', cls: 's1', cap: 'Hours studied together', sub: 'shown once 10 or more students are studying'}
    };
    var hasHours = hrows.length >= 2;
    // table for screen readers (the chart is aria-hidden)
    var tb = fig.querySelector('tbody');
    if (hasHours) fig.querySelector('thead tr').insertAdjacentHTML('beforeend', '<th scope="col">Hours studied together</th>');
    rows.forEach(function (r) {
      var tr = document.createElement('tr');
      tr.innerHTML = '<th scope="row">' + fmt(r.d) + '</th><td>' + r.active + '</td>' + (hasHours ? '<td>' + (r.hours == null ? '' : r.hours) + '</td>' : '');
      tb.appendChild(tr);
    });
    var box = fig.querySelector('.lchart'), tip = fig.querySelector('.ltip');
    var tabs = fig.querySelector('.ltabs'), cap = fig.querySelector('.lcap'), sub = fig.querySelector('.lsub');
    var view = 'active';
    if (hasHours) {
      tabs.hidden = false;
      tabs.querySelectorAll('button').forEach(function (b) {
        b.onclick = function () {
          view = b.dataset.tab;
          tabs.querySelectorAll('button').forEach(function (o) { o.setAttribute('aria-pressed', o === b); });
          draw();
        };
      });
    }
    fig.hidden = false;

    function niceStep(max) {
      if (max <= 5) return 1;
      var raw = max / 4, mag = Math.pow(10, Math.floor(Math.log10(raw))), n = raw / mag;
      return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 5 ? 5 : 10) * mag;
    }
    function draw() {
      var V = VIEWS[view], R = V.rows;
      cap.textContent = V.cap; sub.textContent = V.sub;
      box.querySelectorAll('svg').forEach(function (n) { n.remove(); });
      tip.hidden = true;
      var W = Math.max(260, box.clientWidth), H = W < 480 ? 170 : 190;
      var max = 0; R.forEach(function (r) { max = Math.max(max, r[V.k]); });
      var step = niceStep(max), top = Math.max(step, Math.ceil(max / step) * step);
      var padL = 12 + 7 * String(top.toLocaleString('en-GB')).length, padR = W < 480 ? 92 : 104, padT = 10, padB = 24;
      var x = function (i) { return padL + (W - padL - padR) * (R.length === 1 ? 0 : i / (R.length - 1)); };
      var y = function (v) { return padT + (H - padT - padB) * (1 - v / top); };
      var svg = el('svg', {width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true'}, box);
      for (var v = 0; v <= top; v += step) {
        el('line', {x1: padL, x2: W - padR, y1: y(v), y2: y(v), class: v === 0 ? 'lbase' : 'lgrid'}, svg);
        el('text', {x: padL - 8, y: y(v) + 4, class: 'lax', 'text-anchor': 'end'}, svg).textContent = v.toLocaleString('en-GB');
      }
      [0, Math.floor((R.length - 1) / 2), R.length - 1].forEach(function (i, n) {
        el('text', {x: x(i), y: H - 6, class: 'lax', 'text-anchor': n === 0 ? 'start' : n === 2 ? 'end' : 'middle'}, svg).textContent = fmt(R[i].d);
      });
      // students are whole counts, so a stepped line: each change is its own step. Hours stay a smooth line.
      var d = R.map(function (r, i) {
        var px = x(i).toFixed(1), py = y(r[V.k]).toFixed(1);
        if (!i) return 'M' + px + ' ' + py;
        return V.k === 'active' ? 'H' + px + ' V' + py : 'L' + px + ' ' + py;
      }).join(' ');
      el('path', {d: d, class: 'lline ' + V.cls, pathLength: 1}, svg);
      var last = R[R.length - 1][V.k];
      el('circle', {cx: x(R.length - 1), cy: y(last), r: 4, class: 'ldot ' + V.cls}, svg);
      var t = el('text', {x: x(R.length - 1) + 10, y: y(last) + 4, class: 'lend'}, svg);
      t.textContent = V.name + ' ';
      el('tspan', {class: 'lendv'}, t).textContent = last.toLocaleString('en-GB');
      // hover: crosshair, dot and a tooltip on the nearest day
      var cross = el('line', {y1: padT, y2: H - padB, class: 'lcross', visibility: 'hidden'}, svg);
      var hd = el('circle', {r: 4.5, class: 'ldot ' + V.cls, visibility: 'hidden'}, svg);
      var hit = el('rect', {x: padL, y: 0, width: W - padL - padR + 6, height: H, fill: 'transparent'}, svg);
      var show = function (ev) {
        var bx = svg.getBoundingClientRect(), px = ev.clientX - bx.left;
        var i = Math.max(0, Math.min(R.length - 1, Math.round((px - padL) / (W - padL - padR) * (R.length - 1))));
        var r = R[i], cx = x(i);
        cross.setAttribute('x1', cx); cross.setAttribute('x2', cx); cross.setAttribute('visibility', 'visible');
        hd.setAttribute('cx', cx); hd.setAttribute('cy', y(r[V.k])); hd.setAttribute('visibility', 'visible');
        tip.innerHTML = '<b>' + fmt(r.d) + '</b><span><i class="' + V.cls + '"></i>' + V.name + '<em>' + r[V.k].toLocaleString('en-GB') + '</em></span>';
        tip.hidden = false;
        var tw = tip.offsetWidth, left = cx + 12;
        if (left + tw > W) left = cx - 12 - tw;
        tip.style.left = Math.max(0, left) + 'px'; tip.style.top = padT + 'px';
      };
      var hide = function () { cross.setAttribute('visibility', 'hidden'); hd.setAttribute('visibility', 'hidden'); tip.hidden = true; };
      hit.addEventListener('pointermove', show); hit.addEventListener('pointerdown', show); hit.addEventListener('pointerleave', hide);
    }
    draw();
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(draw, 120); });
  });
})();
