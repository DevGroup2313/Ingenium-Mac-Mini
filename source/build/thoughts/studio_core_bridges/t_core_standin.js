// The shared core on a stand-in app that redraws itself: every change survives a redraw, every change can be undone
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1400, height: 900 } }); const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto('http://127.0.0.1:8773/index.html'); await p.waitForTimeout(500);
  const o = {}; const txt = s => p.evaluate(sel => { const e = document.querySelector(sel); return e ? e.textContent.trim() : null; }, s);
  const redraw = async () => { await p.click('#redraw'); await p.waitForTimeout(350); };
  // 1. rewrite the first paragraph
  await p.click('#intro p:first-child'); await p.waitForTimeout(150);
  o.chosen = await p.evaluate(() => document.querySelector('#intro p').className);
  await p.click('#fsTools [data-fa="rewrite"]'); await p.keyboard.press('End'); await p.keyboard.type(' Rewritten by her.'); await p.click('#fsTools [data-fa="done"]'); await p.waitForTimeout(200);
  o.rewritten = await txt('#intro p'); await redraw(); o.afterRedraw = await txt('#intro p');
  // 2. hide the second paragraph; 3. move card Two up; 4. add a card after card One
  await p.click('#intro p:nth-child(2)'); await p.click('#fsTools [data-fa="hide"]'); await p.waitForTimeout(150);
  await p.click('#cards .card:nth-child(2) h3'); await p.waitForTimeout(100); await p.click('#fsTools [data-fa="wider"]'); await p.click('#fsTools [data-fa="up"]'); await p.waitForTimeout(150);
  o.order = await p.evaluate(() => [...document.querySelectorAll('#cards .card h3')].map(x => x.textContent).join(','));
  await p.click('#cards .card:last-child h3'); await p.click('#fsTools [data-fa="wider"]'); await p.waitForTimeout(100);
  await p.evaluate(() => S.paint('parts', document.getElementById('pane'))); await p.click('#pane [data-fa="add-card"]'); await p.waitForTimeout(150);
  o.cards = await p.evaluate(() => document.querySelectorAll('#cards .card, #cards .fs-card').length);
  await redraw();
  o.afterRedraw2 = await p.evaluate(() => ({ p1: document.querySelector('#intro p').textContent, hidden: document.querySelector('#intro p:nth-child(2)').classList.contains('fs-hid'), order: [...document.querySelectorAll('#cards .card h3')].map(x => x.textContent).join(','), added: !!document.querySelector('#cards .fs-card'), count: S.count() }));
  // 5. her notes are never chosen
  await p.click('#notes'); await p.waitForTimeout(100); o.notesChosen = await p.evaluate(() => document.getElementById('notes').classList.contains('fs-chosen'));
  // 6. French: the English rewrite is not laid over the French words; back in English it is
  await p.evaluate(() => { S.choose(null); }); await p.click('#langKey'); await p.waitForTimeout(350); o.french = await txt('#intro p');
  await p.click('#langKey'); await p.waitForTimeout(350); o.englishAgain = await txt('#intro p');
  // 7. a version from the app as built, then back to main
  await p.evaluate(() => S.paint('versions', document.getElementById('pane'))); await p.fill('#pane [data-fv="name"]', 'A committee'); await p.selectOption('#pane [data-fv="from"]', 'blank'); await p.click('#pane [data-fa="vnew"]'); await p.waitForTimeout(300);
  o.inVersion = await p.evaluate(() => ({ ver: S.verName(), p1: document.querySelector('#intro p').textContent, order: [...document.querySelectorAll('#cards .card h3')].map(x => x.textContent).join(','), added: !!document.querySelector('#cards .fs-card') }));
  await p.click('#pane [data-fa="vuse:"]'); await p.waitForTimeout(300);
  o.backMain = await p.evaluate(() => ({ ver: S.verName(), p1: document.querySelector('#intro p').textContent, order: [...document.querySelectorAll('#cards .card h3')].map(x => x.textContent).join(','), added: !!document.querySelector('#cards .fs-card') }));
  // 8. the outline, the checks, the log
  await p.evaluate(() => S.paint('outline', document.getElementById('pane'))); o.outlineRows = await p.evaluate(() => document.querySelectorAll('#pane .fs-outline li').length);
  await p.evaluate(() => S.paint('checks', document.getElementById('pane'))); await p.click('#pane [data-fa="checks-run"]'); await p.waitForTimeout(300);
  o.checks = await p.evaluate(() => [...document.querySelectorAll('#pane .fs-card0 h4')].map(x => x.textContent).join('|'));
  await p.evaluate(() => S.paint('log', document.getElementById('pane'))); o.logRows = await p.evaluate(() => document.querySelectorAll('#pane .fs-log li').length);
  // 9. undo the middle change (the hide) on its own, then undo everything
  await p.evaluate(() => { const ids = S.steps().map(s => s.id); return ids; });
  await p.evaluate(() => { const st = S.steps().filter(s => s.t === 'hide')[0]; document.querySelector('#pane [data-fa="undo-at:' + st.id + '"]').click(); });
  o.afterUndoAt = await p.evaluate(() => ({ hidden: document.querySelector('#intro p:nth-child(2)').classList.contains('fs-hid'), p1: document.querySelector('#intro p').textContent.slice(-17), order: [...document.querySelectorAll('#cards .card h3')].map(x => x.textContent).join(','), count: S.count() }));
  for (let i = 0; i < 6; i++) await p.evaluate(() => S.undo());
  await redraw();
  o.allUndone = await p.evaluate(() => ({ count: S.count(), p1: document.querySelector('#intro p').textContent, order: [...document.querySelectorAll('#cards .card h3')].map(x => x.textContent).join(','), added: !!document.querySelector('.fs-card') }));
  // 10. Night follows the app
  await p.click('#nightKey'); await p.waitForTimeout(150); o.night = await p.evaluate(() => document.documentElement.classList.contains('fs-night'));
  o.errs = errs; console.log(JSON.stringify(o, null, 1)); await b.close();
})();
