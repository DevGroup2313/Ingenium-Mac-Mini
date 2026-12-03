// The look probe's setup for Ingenium 8.29's browser over a site, as the Mac app lays it (ing_tabs.py, CLEAR_PAGE True).
// Her words (2 December 2026): "I want the side buttons to actually float on top of the webpages"; of the notes, they disrupt "the
// website from running". In 8.22 a page made clear over the sites left them unseen under the app's own ground on her Mac; 8.29 makes
// the page itself clear over the site's place (r428.js, html.wb-clear). This checks that on a Mac's own web view: a stand-in for the
// app's tab host that floats (features.float), the browser opened on a site, a sticky note over it. The probe (PROBE_CLEAR=1) lays
// the page over a magenta ground with the web view's own background off, as the app lays it over a site's view, so wherever the
// page is clear the photograph shows magenta, where the site would show. Injected at the document's start (the host must be there
// first). window.__probe() answers with the site's place, the side keys and the note, in the page's own pixels.
(function () {
  var done = false, errs = [], S = { next: 1, calls: [], rect: null, solid: null, flip: {} };
  window.addEventListener('error', function (e) { errs.push(String(e.message).slice(0, 160)); });
  function push(ev) { setTimeout(function () { if (window.AppTabs) window.AppTabs.native(ev); }, 25); }
  function yes(v) { return function () { return Promise.resolve(v); }; }
  window.pywebview = { api: {
    tabs_hello: yes({ ok: true, platform: 'darwin', win: 1, active: 0, private: false, tabs: [],
      features: { icons: true, dark: true, find: true, print: true, zoom: true, clear: true, private: true, float: true } }),
    tabs_open: function (url) { var id = S.next++; push({ t: 'tab', id: id, url: url, loading: true });
      setTimeout(function () { push({ t: 'tab', id: id, url: url, title: 'An invented page', loading: false, back: false, fwd: false }); }, 300);
      return Promise.resolve(id); },
    tabs_close: yes(true), tabs_show: yes(true), tabs_go: yes(true), tabs_load: yes(true), tabs_theme: yes(true),
    tabs_layout: function (r) { S.rect = r; return Promise.resolve(true); },
    tabs_lower: function (on) { S.calls.push(['lower', on]); return Promise.resolve(true); },
    tabs_solid: function (o) { S.solid = o; return Promise.resolve(true); },
    tabs_clear: yes({ ok: true }), tabs_find: yes({ count: 0 }), tabs_print: yes(true), tabs_zoom: yes(1),
    open_url: yes(true), write_clipboard: yes(true) } };
  window.__mock = S;
  function rect(e) { if (!e) return null; var r = e.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }
  function shown(e) { var s = getComputedStyle(e); return s.display !== 'none' && s.visibility !== 'hidden' && e.getBoundingClientRect().width > 0; }
  window.__probe = function () {
    var keys = [].slice.call(document.querySelectorAll('.rail-btn')).filter(shown).map(rect);
    var notes = [].slice.call(document.querySelectorAll('#notesLayer > *')).filter(function (n) { return n.getBoundingClientRect().width > 40; }).map(rect);
    return { ready: done, ua: navigator.userAgent.replace(/^Mozilla\/5\.0 /, ''), iw: innerWidth, ih: innerHeight, site: S.rect,
      hole: rect(document.querySelector('#page-browser .wb-hole')), keys: keys, notes: notes,
      clear: document.documentElement.classList.contains('wb-clear'), lowered: S.calls.filter(function (c) { return c[1] === true; }).length,
      view: window.IngBrowser && IngBrowser.view ? IngBrowser.view() : '', flip: S.flip, errs: errs.slice(0, 3) };
  };
  /* day and night while a site shows: the page's ground round the site (#wbGround) is painted again from the body's own ground (r428's
     reground). The body's ground fades over 0.3 s from one colour to the next; if Safari's engine starts that fade where it is read, the
     ground round the site would be painted clear. ground() is what the page shows round the site; look() is the body's own, read with the
     fade held */
  function ground() { var g = document.getElementById('wbGround'); return g ? getComputedStyle(g).backgroundColor : null; }
  function look() { var h = document.documentElement, b = document.body; if (!h.classList.contains('wb-clear')) return null;
    b.style.setProperty('transition', 'none', 'important'); h.classList.remove('wb-clear'); var c = getComputedStyle(b).backgroundColor;
    h.classList.add('wb-clear'); void getComputedStyle(b).backgroundColor; b.style.removeProperty('transition'); return c; }
  function theme(v) { if (v) document.body.setAttribute('data-theme', v); else document.body.removeAttribute('data-theme'); }
  function click(re) { var k = [].slice.call(document.querySelectorAll('button,[role=button]')).filter(function (x) { return x.offsetParent && re.test(x.textContent.trim()); })[0]; if (k) k.click(); }
  function later(steps) { var i = 0; (function next() { if (i >= steps.length) return; var s = steps[i++]; setTimeout(function () { try { s[1](); } catch (e) { errs.push('setup: ' + e.message); } next(); }, s[0]); })(); }
  var t = setInterval(function () {
    if (window.__ingReady !== true || !window.IngBrowser) return; clearInterval(t);
    later([
      [2500, function () { click(/^(Enter|Come in|Open straight to the app)$/); try { tourEnd(); } catch (e) {} }],
      [900, function () { var cb = [].slice.call(document.querySelectorAll('input[type=checkbox]')).filter(function (x) { return x.offsetParent && /agree/i.test(((x.closest('label') || x.parentElement || {}).textContent) || ''); })[0]; if (cb && !cb.checked) cb.click(); }],
      [300, function () { click(/^I agree$/); }],
      [900, function () { var k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }],
      [1500, function () { try { tourEnd(); } catch (e) {} try { go('chat'); } catch (e) {} }],
      [600, function () { document.querySelector('.nav-btn[data-page="browser"]').click(); }],
      [2500, function () { IngBrowser.open('https://example.org/'); }],
      [2500, function () { newStickyNote(); }],
      [1500, function () { var ns = [].slice.call(document.querySelectorAll('#notesLayer > *')).filter(function (n) { return n.getBoundingClientRect().width > 40; }), n = ns[ns.length - 1]; if (n) { n.style.left = '420px'; n.style.top = '300px'; } }],
      [1500, function () { var f = S.flip; f.from = document.body.getAttribute('data-theme') || ''; f.g0 = ground(); f.to = f.from === 'night' ? 'day' : 'night'; theme(f.to); }],
      [2500, function () { var f = S.flip; f.g1 = ground(); f.w1 = look(); theme(f.from); }],
      [2500, function () { var f = S.flip; f.g2 = ground(); f.w2 = look(); }],
      [1500, function () { done = true; }]
    ]);
  }, 500);
})();
