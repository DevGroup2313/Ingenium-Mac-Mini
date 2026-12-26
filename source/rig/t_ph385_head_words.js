/* Phaistos 3.85 (26 December 2026): the words at the head of every page stand above the head's picture, in every window.
   The owner's words, of the heads of Mentes, Concordia, the Guide and Settings on the Windows app: they "are blank and empty and only show
   the gold medaillon". In a window up to 1300 points wide their words leave their box (display:contents), and with it lost their place above
   the pool: the title and the paragraph lay under the water, and no check saw it, because each looked at 1440 points or at the words alone.
   Each page's head is opened at five window widths, by Day and by Night; every word of it must stand above any picture of that head.
   (An Ingenium page may be checked too; Vocatio's compass reads there as a picture over words, by design: its ring's words are seen through
   the opening of its case.)

       node rig/t_ph385_head_words.js URL [pages, by commas] [widths, by commas] [light,night]                                        */
const { chromium } = require('playwright');
(async () => { const url = process.argv[2], only = process.argv[3];
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  let bad = 0, n = 0; const errs = [];
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage(); p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(url, { waitUntil: 'load', timeout: 300000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 120000 }).catch(() => {}); await p.waitForTimeout(3500);
  const cb = await p.$('input[type=checkbox]:visible'); if (cb) { await cb.check(); await p.waitForTimeout(200); const g = await p.$('button:has-text("I agree")'); if (g) await g.click(); await p.waitForTimeout(2000); }
  const k = p.locator('button,[role=button]').filter({ hasText: 'Opens straight away' }).first(); if (await k.count()) await k.click(); await p.waitForTimeout(3000);
  await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
  const pages = only ? only.split(',') : await p.evaluate(() => [...document.querySelectorAll('[id^="page-"]')].map(x => x.id.slice(5)));
  console.log('pages', pages.join(' '));
  for (const th of (process.argv[5] || 'light,night').split(',')) for (const w of (process.argv[4] || '1440,1280,1100,1024,390').split(',').map(Number)) { await p.setViewportSize({ width: w, height: w < 500 ? 844 : 800 }); await p.evaluate((t) => { state.theme = t === 'night' ? 'night' : 'day'; applyTheme(); }, th);
    for (const g of pages) { await p.evaluate((x) => { try { go(x); } catch (e) {} window.scrollTo(0, 0); }, g); await p.waitForTimeout(700);
      const r = await p.evaluate((g) => { const pg = document.getElementById('page-' + g); if (!pg || !pg.offsetParent) return { skip: 1 }; const hd = [...pg.querySelectorAll('.tr-head,.bx-head,.phx-plaque,.phx-hero,.page-head,[class*="head"],[class*="hero"],[class*="plaque"]')].filter(x => { const r = x.getBoundingClientRect(); return r.width > 250 && r.height > 90 && r.top < 500 && x.querySelector('canvas,img,svg'); })[0]; if (!hd) return { none: 1 };
        const st = document.createElement('style'); st.textContent = '*{pointer-events:auto !important}'; document.head.appendChild(st); const H = hd.getBoundingClientRect(), out = [], seen = []; const W = document.createTreeWalker(hd, NodeFilter.SHOW_TEXT); let t;
        while ((t = W.nextNode())) { const s = t.textContent.trim(); if (s.length < 3) continue; const e = t.parentElement, c = getComputedStyle(e); if (c.visibility === 'hidden' || c.display === 'none' || +c.opacity < 0.05) continue; if (/^(STYLE|SCRIPT)$/.test(e.tagName)) continue; const R = document.createRange(); R.selectNodeContents(t); const q = [...R.getClientRects()].find(z => z.width > 4 && z.height > 4); if (!q) continue; const x = q.left + Math.min(q.width / 2, 40), y = q.top + q.height / 2; if (x < 0 || y < 0 || x > innerWidth || y > innerHeight || y > H.bottom + 2) continue;
          const L = document.elementsFromPoint(x, y), i = L.findIndex(z => z === e || (hd.contains(z) && z.contains(e) && z !== hd) || e.contains(z)), cv = L.findIndex(z => hd.contains(z) && z !== e && !z.contains(e) && !e.contains(z) && (z.tagName === 'CANVAS' || z.tagName === 'IMG' || /pool|scene|slot/.test(String(z.className)))); seen.push(s.slice(0, 24));
          if (cv >= 0 && (i < 0 || cv < i)) out.push([s.slice(0, 40), L[cv].tagName + '.' + String(L[cv].className).slice(0, 40)]); }
        st.remove(); return { head: String(hd.className).slice(0, 40), h: Math.round(H.height), seen: seen.length, out }; }, g);
      if (r.skip || r.none) continue; n++; if (r.out.length) { bad++; console.log('FAIL', th, w, g, r.head, r.h, JSON.stringify(r.out.slice(0, 4))); } } }
  console.log(bad ? 'BAD ' + bad + ' of ' + n : 'all ' + n + ' heads right', 'errors', JSON.stringify(errs.slice(0, 3))); await b.close(); process.exit(bad ? 1 : 0); })();
