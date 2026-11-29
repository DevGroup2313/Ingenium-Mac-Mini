// node t_817_recently_deleted.js <page url> <picture>: Ingenium 8.17, Recently deleted and Undo (r422), and Vocatio's goals brought back (r188)
let pw; try { pw = require('playwright'); } catch (e) { pw = require('/opt/node-tools/node_modules/playwright'); }
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', (e) => console.log('pageerror', String(e).slice(0, 200)));
  const ready = () => p.waitForFunction(() => window.__ingReady === true, null, { timeout: 600000 });
  await p.goto(process.argv[2], { timeout: 600000 }); await ready(); await p.evaluate(() => localStorage.clear()); await p.reload(); await ready(); await p.waitForTimeout(2000);
  for (let i = 0; i < 4; i++) { await p.evaluate(() => { const v = document.querySelector('.tg-veil'); if (!v) return; const cb = v.querySelector('input[type=checkbox]'); if (cb && !cb.checked) cb.click(); const k = [...v.querySelectorAll('button')].find((x) => /agree|Enter|Continue|Accept/i.test(x.textContent) && !x.disabled); if (k) k.click(); }); await p.waitForTimeout(500); }
  await p.evaluate(() => { const o = document.querySelector('#sioStage .sio-box .sio-orb'); if (o) o.click(); }); await p.waitForTimeout(2500);
  ok(await p.evaluate(() => typeof window.saveState === 'function' && !!window.IngBin && !!window.__r422), 'Recently deleted is there and the save is watched');
  // 1) a conversation removed, then Undo
  await p.evaluate(() => { state.chats = state.chats || []; state.chats.push({ id: 'cA', title: 'Plans for the garden', messages: [{ role: 'me', text: 'Plans for the garden' }] }, { id: 'cB', title: 'Letters to Ada Example', messages: [] }); saveState(); });
  await p.waitForTimeout(3200);
  await p.mouse.click(700, 450); await p.evaluate(() => { state.chats = state.chats.filter((c) => c.id !== 'cA'); saveState(); });
  await p.waitForTimeout(3200);
  const t1 = await p.evaluate(() => { const t = document.getElementById('r422Toast'); return t && t.classList.contains('on') ? t.textContent : ''; });
  ok(/Plans for the garden/.test(t1), 'the notice names the removed conversation: ' + t1.slice(0, 80));
  ok(await p.evaluate(() => IngBin.list().length === 1 && IngBin.list()[0].kind === 'Conversation'), 'it is in Recently deleted, as a Conversation');
  await p.click('#r422Toast .r422-undo'); await p.waitForTimeout(600);
  ok(await p.evaluate(() => state.chats.map((c) => c.id).join(',').indexOf('cA') >= 0 && state.chats.findIndex((c) => c.id === 'cA') < state.chats.findIndex((c) => c.id === 'cB')), 'Undo brings it back in its own place');
  ok(await p.evaluate(() => IngBin.list().length === 0), 'and Recently deleted is empty again');
  // 2) Vocatio: a goal added and removed with its own keys, then Ctrl+Z
  const hasCareer = await p.evaluate(() => !!document.querySelector('.dock .nav-btn[data-page="career"]'));
  if (hasCareer) {
    await p.evaluate(() => document.querySelector('.dock .nav-btn[data-page="career"]').click()); await p.waitForTimeout(2000);
    await p.evaluate(() => { const t = [...document.querySelectorAll('#cs button, #cs [role=tab]')].find((x) => /^\s*Cursus\b/.test(x.textContent)); if (t) t.click(); }); await p.waitForTimeout(1200);
    await p.evaluate(() => { const k = [...document.querySelectorAll('#cs button')].find((x) => /\+ A goal/.test(x.textContent)); if (k) k.click(); }); await p.waitForTimeout(900);
    await p.evaluate(() => { const i = [...document.querySelectorAll('#cs input[type=text]')].find((x) => /DPhil place/.test(x.placeholder)); if (i) { i.value = 'A small garden by spring'; i.dispatchEvent(new Event('input', { bubbles: true })); } });
    await p.evaluate(() => { const k = [...document.querySelectorAll('#cs button')].find((x) => /Add the goal/.test(x.textContent)); if (k) k.click(); }); await p.waitForTimeout(3200);
    const had = await p.evaluate(() => JSON.stringify(state.career || {}).indexOf('A small garden by spring') >= 0); ok(had, 'the goal was added through Vocatio');
    await p.mouse.click(700, 120);
    await p.evaluate(() => { const k = [...document.querySelectorAll('#cs button')].find((x) => /Remove the goal/.test(x.textContent)); if (k) k.click(); }); await p.waitForTimeout(900);
    await p.evaluate(() => { const y = [...document.querySelectorAll('button')].find((x) => x.offsetParent && /^Yes, do it$/.test(x.textContent.trim())); if (y) y.click(); }); await p.waitForTimeout(3500);
    ok(await p.evaluate(() => JSON.stringify(state.career || {}).indexOf('A small garden by spring') < 0), 'Vocatio removed the goal');
    ok(await p.evaluate(() => IngBin.list().some((e) => e.kind === 'Goal' && /garden/.test(e.title))), 'the goal is in Recently deleted, as a Goal');
    await p.mouse.click(700, 120); await p.keyboard.press('Control+z'); await p.waitForTimeout(1500);
    ok(await p.evaluate(() => JSON.stringify(state.career || {}).indexOf('A small garden by spring') >= 0), 'Ctrl+Z brings the goal back');
    ok(await p.evaluate(() => document.getElementById('cs') && document.getElementById('cs').textContent.indexOf('A small garden by spring') >= 0), 'and Vocatio shows it again');
    // removed once more, then brought back in place, from Cursus's own Removed goals (r188)
    await p.mouse.click(700, 120);
    await p.evaluate(() => { const k = [...document.querySelectorAll('#cs button')].find((x) => /Remove the goal/.test(x.textContent)); if (k) k.click(); }); await p.waitForTimeout(900);
    await p.evaluate(() => { const y = [...document.querySelectorAll('button')].find((x) => x.offsetParent && /^Yes, do it$/.test(x.textContent.trim())); if (y) y.click(); }); await p.waitForTimeout(3500);
    await p.evaluate(() => { const t = [...document.querySelectorAll('#cs button, #cs [role=tab]')].find((x) => /^\s*Cursus\b/.test(x.textContent)); if (t) t.click(); }); await p.waitForTimeout(1200);
    const fold = await p.evaluate(() => { const d = [...document.querySelectorAll('#cs details.r422-gone')].find((x) => /Removed goals/.test(x.textContent)); if (!d) return false; d.open = true; const k = [...d.querySelectorAll('button')].find((x) => /Bring it back/.test(x.textContent)); if (k) k.click(); return !!k; });
    ok(fold, "Cursus shows Removed goals, with Bring it back");
    await p.waitForTimeout(1500);
    ok(await p.evaluate(() => JSON.stringify(state.career || {}).indexOf('A small garden by spring') >= 0), 'Bring it back, in Vocatio, restores the goal in place');
  } else console.log('SKIP no Vocatio in this page');
  // 3) the room: removed again, kept after a reload, opened from Settings, brought back there
  await p.mouse.click(700, 450); await p.evaluate(() => { state.chats = state.chats.filter((c) => c.id !== 'cB'); saveState(); }); await p.waitForTimeout(3200);
  await p.waitForTimeout(800); await p.reload(); await ready(); await p.waitForTimeout(2500);
  await p.evaluate(() => { const o = document.querySelector('#sioStage .sio-box .sio-orb'); if (o) o.click(); }); await p.waitForTimeout(2500);
  ok(await p.evaluate(() => IngBin.list().some((e) => /Ada Example/.test(e.title))), 'Recently deleted keeps it after the app is opened again');
  await p.evaluate(() => document.querySelector('.dock .nav-btn[data-page="settings"]').click()); await p.waitForTimeout(1500);
  const btn = await p.evaluate(() => !!document.getElementById('r422Open')); ok(btn, 'Settings has Recently deleted beside Recover an earlier moment');
  await p.evaluate(() => { const b = document.getElementById('r422Open'); if (b) b.click(); else IngBin.open(); }); await p.waitForTimeout(800);
  await p.screenshot({ path: process.argv[3] });
  await p.evaluate(() => { const r = [...document.querySelectorAll('#r422Bin .r422-row')].find((x) => /Ada Example/.test(x.textContent)); if (r) r.querySelector('.btn.primary').click(); }); await p.waitForTimeout(800);
  ok(await p.evaluate(() => state.chats.some((c) => c.id === 'cB')), 'Bring it back, in Recently deleted, restores it');
  await b.close();
})();
