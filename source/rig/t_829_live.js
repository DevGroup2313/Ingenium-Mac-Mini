// Ingenium 8.29 and Phaistos 3.21 (Clavis 172 too): the site stays live under the app's own parts, and the side keys float over it.
// Her words (2 December 2026): "the side buttons are still not actually floating on the websites' pages on Ingenium's web browser, it just
// has a [thinner] column. I want that gone. I want the side buttons to actually float on top of the webpages. Also the sticky notes do
// float on top of the website pages but they still everything going on on the website and disrupts the website from running ... fix the
// issue at the root ... in Ingenium's, Phaistos, and Clavis' web browsers and make sure that it does not get added to the upcoming Lakay
// app web browser."
// The root: with a site's view over the page (Windows always, the Mac since 8.23), every note, key or menu over the site set it aside
// under a still picture (tabs_lower), and the side keys kept a column. Now, against a stand-in for the family's tab host:
//   the Mac (features.float): the site runs to the window's edge, the page tells the app where its keys and notes stand (tabs_solid), the
//     site is never set aside, and no pixel of the page is drawn over the site anywhere else (a screenshot with no background: every
//     pixel of the site's place outside the app's parts is clear, save the parts' own soft shadows at their edges, as over any page),
//     so the site shows through the page as Clavis's does;
//   Windows (features.cut): the same, each part with its corners' radius (the host cuts it out of the site's window), and the site set
//     aside only under a sheet over all of it.
//   node rig/t_829_live.js <page url> <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs'); const { execFileSync } = require('child_process');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 900))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
const PNG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==';
/* the measure of a screenshot with no background: is any pixel of the site's place drawn by the page, outside the app's own parts? */
const CLEAR_PY = `
import json,sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGBA'); W,H=im.size; px=im.load()
st=json.loads(sys.argv[2]); r=st['rect']; sol=st['solid']['rects'] if st['solid'] else []
x0,y0,x1,y1=int(r['x'])+2,int(r['y'])+2,int(r['x']+r['w'])-2,int(r['y']+r['h'])-2
def gap(x,y):
    g=9999
    for q in sol:
        dx=max(q[0]-x,0,x-(q[0]+q[2])); dy=max(q[1]-y,0,y-(q[1]+q[3])); g=min(g,max(dx,dy))
    return g
# a part's own soft shadow may fall a little way onto the site (the keys', the note's, and the bar's above the site), as over any page;
# so near a part (within 28 points) or under the bar (the site's top 16 points) only a pixel more than 43% covered counts as drawn; and
# within 60 points of a part, or of the bar above the site, a shadow's pixel (black or nearly, at most 80% covered) never counts: by
# night the note's and the bar's shadows are darker and reach further (the bar's fades out within about 55 points). Anywhere else, any
# pixel more than 10% covered counts. A ground over the site is never a shadow: it is coloured, or it fully covers.
n=0; tot=0; pts=[]; soft=0; hist={}
for y in range(y0,y1,3):
    for x in range(x0,x1,3):
        g=gap(x,y)
        if g<=3: continue
        tot+=1; a=px[x,y][3]
        if a==0: continue
        near=g<=28 or y<y0+16
        hist[(a//16)*16]=hist.get((a//16)*16,0)+1
        shade=(g<=60 or y<y0+60) and max(px[x,y][:3])<=40 and a<=204
        if a>(110 if near else 25) and not shade:
            n+=1
            if len(pts)<12 and (not pts or abs(pts[-1][0]-x)+abs(pts[-1][1]-y)>40): pts.append((x,y,px[x,y],g))
        else: soft+=1
print(json.dumps({'checked':tot,'drawn':n,'soft':soft,'hist':sorted(hist.items()),'pts':pts}))
`;
function host(platform, feat) { return `(() => { const S = { next: 1, info: {}, active: 0, calls: [] }; const PNG = '${PNG}';
  const push = ev => setTimeout(() => { if (window.AppTabs) window.AppTabs.native(ev); }, 25);
  const done = (id, url) => setTimeout(() => { if (!S.info[id]) return; S.info[id].loading = false; S.info[id].title = 'An invented page ' + id; push({ t: 'tab', id, url, title: S.info[id].title, loading: false, back: true, fwd: false }); }, 300);
  window.pywebview = { api: {
    tabs_hello: () => Promise.resolve({ ok: true, platform: '${platform}', win: 1, active: 0, private: false, tabs: [], features: Object.assign({ icons: true, dark: true, find: true, print: true, zoom: true, clear: true, private: true }, ${JSON.stringify(feat)}) }),
    tabs_open: (url, active, priv) => { const id = S.next++; S.info[id] = { url, loading: true, private: !!priv }; S.calls.push(['open', url, !!active, !!priv]); push({ t: 'tab', id, url, loading: true, private: !!priv }); done(id, url); return Promise.resolve(id); },
    tabs_close: (id, next) => { S.calls.push(['close', id, next]); delete S.info[id]; return Promise.resolve(true); },
    tabs_show: id => { S.calls.push(['show', id]); S.active = id; return Promise.resolve(true); },
    tabs_go: (id, what) => { S.calls.push(['go', id, what]); return Promise.resolve(true); },
    tabs_load: (id, url) => { S.calls.push(['load', id, url]); push({ t: 'tab', id, url, loading: true }); done(id, url); return Promise.resolve(true); },
    tabs_layout: r => { S.calls.push(['layout', r]); S.rect = r; return Promise.resolve(true); },
    tabs_lower: on => { S.calls.push(['lower', on]); if (on) push({ t: 'snap', id: S.active, src: PNG }); return Promise.resolve(true); },
    tabs_theme: o => { S.calls.push(['theme', o]); return Promise.resolve(true); },
    tabs_clear: o => Promise.resolve({ ok: true }),
    tabs_find: (id, q, back) => Promise.resolve({ count: q ? 3 : 0 }),
    tabs_print: id => Promise.resolve(true),
    tabs_zoom: (id, how) => Promise.resolve(1),
    tabs_solid: o => { S.calls.push(['solid', o]); S.solid = o; return Promise.resolve(true); },
    open_url: u => { S.calls.push(['out', u]); return Promise.resolve(true); },
    write_clipboard: t => Promise.resolve(true) } };
  window.__mock = S; })()`; }
async function enter(p) {
  await p.waitForFunction(() => window.__ingReady === true && window.IngBrowser, null, { timeout: 600000 }); await sleep(2500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in|Open straight to the app)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await sleep(800);
  /* Phaistos's Courtyard: in through its first orb (the same test serves Phaistos 3.21) */
  await p.evaluate(() => { const b = [...document.querySelectorAll('button,[role=button]')].find(x => x.offsetParent && /Opens straight away/.test(x.textContent)); if (b) b.click(); });
  await sleep(1500);
  await p.evaluate(() => { const cb = [...document.querySelectorAll('input[type=checkbox]')].find(x => x.offsetParent && /agree/i.test((x.closest('label') || x.parentElement || {}).textContent || '')); if (cb && !cb.checked) cb.click(); });
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(I agree)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); }); await sleep(900);
  await p.evaluate(() => { const k = document.querySelector('#sioStage .sio-orb'); if (k) k.click(); }); await sleep(1500); await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
}
(async () => {
  const b = await pw.chromium.launch();
  for (const [name, platform, feat] of [['Mac', 'darwin', { float: true }], ['Windows', 'win32', { float: false, cut: true }]]) {
    const W = 1440, H = 900;
    const ctx = await b.newContext({ viewport: { width: W, height: H } }); const p = await ctx.newPage(); p.setDefaultTimeout(120000);
    const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
    await p.addInitScript(host(platform, feat)); await p.goto(URL_, { timeout: 600000 }); await enter(p);
    await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await sleep(600);
    await p.evaluate(() => document.querySelector('.nav-btn[data-page="browser"]').click()); await sleep(2500);
    await p.evaluate(() => window.IngBrowser.open('https://example.org/')); await sleep(2200);
    const site = await p.evaluate(() => { const r = __mock.rect, h = document.querySelector('#page-browser .wb-hole').getBoundingClientRect();
      const keys = [...document.querySelectorAll('.rail-btn')].filter(k => { const s = getComputedStyle(k), q = k.getBoundingClientRect(); return s.display !== 'none' && s.visibility !== 'hidden' && q.width > 0; });
      return { rect: r, hole: [Math.round(h.left), Math.round(h.top), Math.round(h.width), Math.round(h.height)], view: window.IngBrowser.view(), cls: document.documentElement.classList.contains('wb-sidekeys'),
        keys: keys.map(k => { const q = k.getBoundingClientRect(); return [k.id || k.className, Math.floor(q.left), Math.floor(q.top), Math.ceil(q.width), Math.ceil(q.height)]; }) }; });
    ok(site.view === 'site' && site.rect && site.rect.w === site.hole[2] - 2 && site.rect.x + site.rect.w >= W - 3 && !site.cls,
      name + ': the site runs to the window\'s right edge, no column held back for the keys', site);
    ok(site.keys.length >= 4 && site.keys.every(k => k[1] >= site.hole[0] && k[1] + k[3] <= site.hole[0] + site.hole[2] + 1), name + ': the side keys stand over the site itself', site.keys);
    await sleep(1200);
    const told = await p.evaluate(() => { const s = __mock.solid, keys = [...document.querySelectorAll('.rail-btn')].filter(k => { const st = getComputedStyle(k); return st.display !== 'none' && st.visibility !== 'hidden' && k.getBoundingClientRect().width > 0; });
      if (!s) return null; const hit = k => { const q = k.getBoundingClientRect(); return s.rects.find(r => Math.abs(r[0] - Math.floor(q.left)) <= 2 && Math.abs(r[1] - Math.floor(q.top)) <= 2); };
      return { n: keys.length, told: keys.filter(hit).length, round: keys.filter(k => { const r = hit(k); return r && r.length === 5 && r[4] > 0; }).length, modal: s.modal }; });
    ok(told && told.n >= 4 && told.told === told.n && told.modal === false, name + ': the app is told where each side key stands (tabs_solid)', told);
    if (platform === 'win32') ok(told && told.round === told.n, name + ': each key with its corners\' radius, so Windows cuts it round', told);
    /* a sticky note over the live site */
    const lowBefore = await p.evaluate(() => __mock.calls.filter(c => c[0] === 'lower' && c[1] === true).length);
    await p.evaluate(() => { try { newStickyNote(); } catch (e) { window.__noteErr = String(e); } }); await sleep(1500);
    const note = await p.evaluate(() => { const ns = [...document.querySelectorAll('#notesLayer > *')].filter(n => n.getBoundingClientRect().width > 40); const n = ns[ns.length - 1];
      if (!n) return { none: true, err: window.__noteErr || '' }; n.style.left = '420px'; n.style.top = '300px'; return { ok: true }; });
    await sleep(1500);
    const nr = await p.evaluate(() => { const ns = [...document.querySelectorAll('#notesLayer > *')].filter(n => n.getBoundingClientRect().width > 40), n = ns[ns.length - 1]; if (!n) return null;
      const q = n.getBoundingClientRect(), h = document.querySelector('#page-browser .wb-hole').getBoundingClientRect(), s = __mock.solid;
      return { r: [Math.floor(q.left), Math.floor(q.top), Math.ceil(q.width), Math.ceil(q.height)], over: q.left >= h.left && q.right <= h.right && q.top >= h.top && q.bottom <= h.bottom,
        told: !!s && s.rects.some(r => Math.abs(r[0] - Math.floor(q.left)) <= 2 && Math.abs(r[1] - Math.floor(q.top)) <= 2), lowered: __mock.calls.filter(c => c[0] === 'lower' && c[1] === true).length }; });
    ok(note && note.ok && nr && nr.over, name + ': a sticky note floats over the live site', { note, nr });
    ok(nr && nr.told, name + ': the app is told where the note stands', nr);
    ok(nr && nr.lowered === lowBefore, name + ': the note never sets the site aside under a still picture (the site keeps running)', { before: lowBefore, after: nr && nr.lowered });
    await p.screenshot({ path: OUT + '/live_' + name + '.png' });
    if (platform === 'darwin') {
      /* the page clear over the site: a screenshot with no background, every pixel of the site's place outside the app's parts fully clear;
         in every look the page can wear, by day and by night, and in Phaistos in each of its colours, Light blue and Blush (Phaistos 3.21:
         its own ground by day, a rule as strong as the clearing one and after it, stood over the site and hid it) */
      const st = await p.evaluate(() => ({ clear: document.documentElement.classList.contains('wb-clear'), solid: __mock.solid, rect: __mock.rect }));
      ok(st.clear, name + ': the page is made clear over the site (wb-clear)', st.clear);
      const looks = await p.evaluate(() => { window.__look0 = { theme: document.body.getAttribute('data-theme'), pal: document.documentElement.getAttribute('data-phx-pal') };
        return __look0.pal ? [['in Light blue by day', 'day', 'sky'], ['in Light blue by night', 'night', 'sky'], ['in Blush by day', 'day', 'blush'], ['in Blush by night', 'night', 'blush']]
          : [['by day', 'day', null], ['by night', 'night', null]]; });
      for (const [look, theme, pal] of looks) {
        await p.evaluate(([theme, pal]) => { const b = document.body, h = document.documentElement, d = __look0.theme && __look0.theme !== 'night' ? __look0.theme : null;
          if (theme === 'night') b.setAttribute('data-theme', 'night'); else if (d) b.setAttribute('data-theme', d); else b.removeAttribute('data-theme');
          if (pal) h.setAttribute('data-phx-pal', pal); }, [theme, pal]);
        await sleep(1200);
        const s2 = await p.evaluate(() => ({ solid: __mock.solid, rect: __mock.rect, clear: document.documentElement.classList.contains('wb-clear') }));
        const file = OUT + '/clear_' + name + '_' + look.replace(/\W+/g, '_') + '.png';
        await p.screenshot({ path: file, omitBackground: true });
        const rep = JSON.parse(execFileSync('python3', ['-c', CLEAR_PY, file, JSON.stringify(s2)]).toString());
        let who = [];
        if (rep.drawn) who = await p.evaluate(pts => pts.map(([x, y]) => [x, y, document.elementsFromPoint(x, y).slice(0, 5).map(e => (e.id ? '#' + e.id : e.tagName.toLowerCase() + '.' + String(e.className || '').split(' ').slice(0, 2).join('.')) + ' bg:' + getComputedStyle(e).backgroundColor + ' img:' + getComputedStyle(e).backgroundImage.slice(0, 30))]), rep.pts);
        console.log('    (' + look + ': ' + rep.soft + ' faint shadow points beside the parts; alpha counts by 16: ' + JSON.stringify(rep.hist) + ')');
        ok(s2.clear && rep.checked > 10000 && rep.drawn === 0, name + ' ' + look + ': no pixel of the page is drawn over the site outside the app\'s parts and their soft shadows (' + rep.checked + ' points checked)', { drawn: rep.drawn, pts: rep.pts.slice(0, 6), who: who.slice(0, 4) });
        /* and the page's own ground, painted round the site, is the look's own (by night night's, in Blush Blush's) */
        const gr = await p.evaluate(() => { const h = document.documentElement, g = document.getElementById('wbGround'); if (!g) return { none: true };
          const gs = getComputedStyle(g), was = { c: gs.backgroundColor, i: gs.backgroundImage.slice(0, 200) };
          /* (the body's ground fades over 0.3 s from one colour to the next: it is read with the fade held, else it reads as the clear page) */
          const bd = document.body; bd.style.setProperty('transition', 'none', 'important');
          h.classList.remove('wb-clear'); const bs = getComputedStyle(bd), want = { c: bs.backgroundColor, i: bs.backgroundImage.slice(0, 200) }; h.classList.add('wb-clear');
          void getComputedStyle(bd).backgroundColor; bd.style.removeProperty('transition');
          return { ground: was, want, same: was.c === want.c && was.i === want.i }; });
        ok(gr.same, name + ' ' + look + ': the page\'s ground round the site is this look\'s own', gr);
      }
      await p.evaluate(() => { const b = document.body, h = document.documentElement; if (__look0.theme) b.setAttribute('data-theme', __look0.theme); else b.removeAttribute('data-theme');
        if (__look0.pal) h.setAttribute('data-phx-pal', __look0.pal); }); await sleep(900);
    }
    /* a sheet over all of it (a stand-in veil over the whole window) */
    await p.evaluate(() => { const v = document.createElement('div'); v.id = 't829veil'; v.style.cssText = 'position:fixed;inset:0;z-index:900;background:rgba(0,0,0,.3)'; document.body.appendChild(v); }); await sleep(1500);
    const mv = await p.evaluate(() => ({ modal: !!(__mock.solid && __mock.solid.modal), lowered: __mock.calls.filter(c => c[0] === 'lower').slice(-1)[0] }));
    if (platform === 'win32') ok(mv.modal && mv.lowered && mv.lowered[1] === true, name + ': a sheet over all of it sets the site aside under its still picture (as before)', mv);
    else ok(mv.modal && !(mv.lowered && mv.lowered[1] === true), name + ': a sheet over all of it: the site stays live beneath, the sheet takes every press', mv);
    await p.evaluate(() => document.getElementById('t829veil').remove()); await sleep(1500);
    const back = await p.evaluate(() => ({ modal: !!(__mock.solid && __mock.solid.modal), lowered: __mock.calls.filter(c => c[0] === 'lower').slice(-1)[0] }));
    ok(!back.modal && !(back.lowered && back.lowered[1] === true), name + ': the sheet gone, the live site is back', back);
    ok(!errs.length, name + ': no page errors', errs);
    await ctx.close();
  }
  /* a host that can neither float nor cut keeps the column (8.27), so the keys are never covered */
  {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); p.setDefaultTimeout(120000);
    await p.addInitScript(host('win32', { float: false })); await p.goto(URL_, { timeout: 600000 }); await enter(p);
    await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await sleep(600);
    await p.evaluate(() => document.querySelector('.nav-btn[data-page="browser"]').click()); await sleep(2000);
    await p.evaluate(() => window.IngBrowser.open('https://example.org/')); await sleep(2000);
    const o = await p.evaluate(() => ({ rect: __mock.rect, cls: document.documentElement.classList.contains('wb-sidekeys') }));
    ok(o.rect && o.rect.x + o.rect.w <= 1440 - 64 && o.cls, 'a host that can neither float nor cut: the keys keep their column (as in 8.27)', o);
    await ctx.close();
  }
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})();
