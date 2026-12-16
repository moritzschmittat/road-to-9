/* Soft-launch card on the homepage: totals from public_stats() and the growth chart from public_growth()
   (supabase/014 and 015). Totals only. If the database doesn't answer, only the sentence shows. */
(function () {
  var card = document.getElementById('launch');
  if (!card || !window.fetch) return;
  var url = card.dataset.url, key = card.dataset.key;
  var rpc = function (name) {
    return fetch(url + '/rest/v1/rpc/' + name, {method: 'POST', headers: {apikey: key, 'Content-Type': 'application/json'}, body: '{}'})
      .then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; });
  };
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  var fmt = function (iso) { var p = iso.split('-'); return +p[2] + ' ' + MON[+p[1] - 1]; };
  var NS = 'http://www.w3.org/2000/svg';
  var el = function (tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };

  rpc('public_stats').then(function (s) {
    if (!s || !s.active) return;
    card.querySelectorAll('[data-k]').forEach(function (d) {
      var v = s[d.dataset.k]; if (v == null) return;
      d.hidden = false; d.querySelector('dd').textContent = Number(v).toLocaleString('en-GB');
    });
    card.querySelector('.lstats').hidden = false;
  });

  rpc('public_growth').then(function (rows) {
    if (!rows || rows.length < 7) return;   // a week at least, or a chart says nothing
    var fig = card.querySelector('.lgrowth');
    var SERIES = [
      {k: 'students', name: 'Signed up', cls: 's1'},
      {k: 'active', name: 'Studying', cls: 's2'}
    ];
    // table for screen readers (the chart is aria-hidden)
    var tb = fig.querySelector('tbody');
    rows.forEach(function (r) {
      var tr = document.createElement('tr');
      tr.innerHTML = '<th scope="row">' + fmt(r.d) + '</th><td>' + r.students + '</td><td>' + r.active + '</td>';
      tb.appendChild(tr);
    });
    var box = fig.querySelector('.lchart'), tip = fig.querySelector('.ltip');
    fig.hidden = false;

    function draw() {
      box.querySelectorAll('svg').forEach(function (n) { n.remove(); });
      var W = Math.max(260, box.clientWidth), H = W < 480 ? 170 : 190;
      var padL = 26, padR = W < 480 ? 84 : 96, padT = 10, padB = 24;
      var max = 0; rows.forEach(function (r) { max = Math.max(max, r.students, r.active); });
      var step = max <= 5 ? 1 : max <= 10 ? 2 : max <= 25 ? 5 : max <= 50 ? 10 : Math.ceil(max / 50) * 10;
      var top = Math.max(step, Math.ceil(max / step) * step);
      var x = function (i) { return padL + (W - padL - padR) * (rows.length === 1 ? 0 : i / (rows.length - 1)); };
      var y = function (v) { return padT + (H - padT - padB) * (1 - v / top); };
      var svg = el('svg', {width: W, height: H, viewBox: '0 0 ' + W + ' ' + H, 'aria-hidden': 'true'}, box);
      // recessive grid and y labels
      for (var v = 0; v <= top; v += step) {
        el('line', {x1: padL, x2: W - padR, y1: y(v), y2: y(v), class: v === 0 ? 'lbase' : 'lgrid'}, svg);
        el('text', {x: padL - 8, y: y(v) + 4, class: 'lax', 'text-anchor': 'end'}, svg).textContent = v;
      }
      // x labels: first, middle, last
      [0, Math.floor((rows.length - 1) / 2), rows.length - 1].forEach(function (i, n) {
        el('text', {x: x(i), y: H - 6, class: 'lax', 'text-anchor': n === 0 ? 'start' : n === 2 ? 'end' : 'middle'}, svg).textContent = fmt(rows[i].d);
      });
      // lines, end dots, direct labels (kept apart if the ends are close)
      var ends = SERIES.map(function (s) { return {s: s, y: y(rows[rows.length - 1][s.k])}; });
      if (Math.abs(ends[0].y - ends[1].y) < 16) {
        var mid = (ends[0].y + ends[1].y) / 2, up = ends[0].y <= ends[1].y ? 0 : 1;
        ends[up].ly = mid - 8; ends[1 - up].ly = mid + 8;
      } else ends.forEach(function (e) { e.ly = e.y; });
      SERIES.forEach(function (s, si) {
        var d = rows.map(function (r, i) { return (i ? 'L' : 'M') + x(i).toFixed(1) + ' ' + y(r[s.k]).toFixed(1); }).join(' ');
        el('path', {d: d, class: 'lline ' + s.cls}, svg);
        var last = rows[rows.length - 1][s.k];
        el('circle', {cx: x(rows.length - 1), cy: y(last), r: 4, class: 'ldot ' + s.cls}, svg);
        var t = el('text', {x: x(rows.length - 1) + 10, y: ends[si].ly + 4, class: 'lend'}, svg);
        t.textContent = s.name + ' ';
        el('tspan', {class: 'lendv'}, t).textContent = last;
      });
      // hover: crosshair, dots and a tooltip on the nearest day
      var cross = el('line', {y1: padT, y2: H - padB, class: 'lcross', visibility: 'hidden'}, svg);
      var hd = SERIES.map(function (s) { return el('circle', {r: 4.5, class: 'ldot hov ' + s.cls, visibility: 'hidden'}, svg); });
      var hit = el('rect', {x: padL, y: 0, width: W - padL - padR + 6, height: H, fill: 'transparent'}, svg);
      var show = function (ev) {
        var bx = svg.getBoundingClientRect(), px = ev.clientX - bx.left;
        var i = Math.round((px - padL) / (W - padL - padR) * (rows.length - 1));
        i = Math.max(0, Math.min(rows.length - 1, i));
        var r = rows[i], cx = x(i);
        cross.setAttribute('x1', cx); cross.setAttribute('x2', cx); cross.setAttribute('visibility', 'visible');
        SERIES.forEach(function (s, si) { hd[si].setAttribute('cx', cx); hd[si].setAttribute('cy', y(r[s.k])); hd[si].setAttribute('visibility', 'visible'); });
        tip.innerHTML = '<b>' + fmt(r.d) + '</b>' + SERIES.map(function (s) {
          return '<span><i class="' + s.cls + '"></i>' + s.name + '<em>' + r[s.k] + '</em></span>';
        }).join('');
        tip.hidden = false;
        var tw = tip.offsetWidth, left = cx + 12;
        if (left + tw > W) left = cx - 12 - tw;
        tip.style.left = Math.max(0, left) + 'px'; tip.style.top = padT + 'px';
      };
      var hide = function () { cross.setAttribute('visibility', 'hidden'); hd.forEach(function (c) { c.setAttribute('visibility', 'hidden'); }); tip.hidden = true; };
      hit.addEventListener('pointermove', show); hit.addEventListener('pointerdown', show); hit.addEventListener('pointerleave', hide);
    }
    draw();
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(draw, 120); });
  });
})();
