// Ingenium 8.19 (rig/t_819_links.js): every link leaves the app again. Her words (29 November 2026): "I have tried to open HuggingFace,
// Ollama and every other provider listed on the 'Find models' page ... and nothing happened". Played as the Mac app is: a bridge with
// open_url, and a window opened by script dropped.
//   node rig/t_819_links.js <Ingenium page url>
// Checks: in a computer app (a pywebview bridge with open_url) a press on a link to another site reaches open_url, once, with its address;
// no window is opened by script (the Mac drops those); What is new lists 8.19 first
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL_] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 500))); c ? pass++ : fail++; };
const BRIDGE = () => { if (window.top !== window) return; window.__opened = []; window.__scriptWins = 0;
  window.pywebview = { api: { open_url: (u) => { window.__opened.push(u); return Promise.resolve({ ok: true }); } } };
  const WO = window.open; window.open = function () { window.__scriptWins++; return null; }; };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 950 } }); await ctx.addInitScript(BRIDGE);
  const p = await ctx.newPage(); p.setDefaultTimeout(120000); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  let pops = 0; ctx.on('page', () => pops++);
  await p.goto(URL_, { timeout: 600000 }); await p.waitForFunction(() => window.__ingReady === true && window.IngR385, null, { timeout: 600000, polling: 1000 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => x.textContent.trim() === 'Enter' && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(1200);
  await p.evaluate(() => { go('models'); try { IngRooms.open('models', 'find'); } catch (e) {} }); await p.waitForTimeout(1500);
  for (const [label, want] of [['Open Hugging Face', 'https://huggingface.co/models?library=gguf&sort=trending'], ['Sign in', 'https://huggingface.co/login'], ["Open Ollama's library", 'https://ollama.com/library']]) {
    const box = await p.evaluate((label) => { const a = [...document.querySelectorAll('#fmSites .fm-k')].find(k => k.textContent.replace('↗', '').trim() === label && k.offsetParent); if (!a) return null; a.scrollIntoView({ block: 'center' }); const r = a.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2 }; }, label);
    await p.evaluate(() => { window.__opened = []; window.__scriptWins = 0; });
    if (box) { await p.mouse.click(box.x, box.y); await p.waitForTimeout(600); }
    const r = await p.evaluate(() => ({ opened: window.__opened.slice(), scriptWins: window.__scriptWins }));
    ok(box && r.opened.length === 1 && r.opened[0] === want && r.scriptWins === 0, label + ': handed to the app once, with its address, and no window opened by script', r);
  }
  // a module's own window.open of another site goes to the app too
  const r2 = await p.evaluate(async () => { window.__opened = []; window.__scriptWins = 0; window.open('https://www.kaggle.com/models', '_blank', 'noopener'); await new Promise(r => setTimeout(r, 300)); return { opened: window.__opened.slice(), scriptWins: window.__scriptWins }; });
  ok(r2.opened[0] === 'https://www.kaggle.com/models' && r2.scriptWins === 0, "a part of the page asking for another site's window: handed to the app", r2);
  // the app's own windows (same address) are not taken
  const r3 = await p.evaluate(async () => { window.__opened = []; window.__scriptWins = 0; window.open(location.href.split('#')[0] + '#ingapp=tabula', '_blank'); return { opened: window.__opened.slice(), scriptWins: window.__scriptWins }; });
  ok(r3.opened.length === 0 && r3.scriptWins === 1, "a window of the app's own address is left to the page, as before", r3);
  ok(pops === 0, 'no browser window was opened by the page itself', pops);
  // What is new: 8.19 first, newest first all the way down
  const wn = await p.evaluate(() => { try { go('guide'); } catch (e) {} const L = (window.IngTourNow && IngTourNow.whatsNew()) || []; return { first: L.slice(0, 3).map(x => x[0]), n: L.length, sorted: L.every((x, i) => !i || (function (a, b) { a = a.split('.').map(Number); b = b.split('.').map(Number); for (let k = 0; k < Math.max(a.length, b.length); k++) { if ((a[k] || 0) !== (b[k] || 0)) return (a[k] || 0) < (b[k] || 0); } return true; })(x[0], L[i - 1][0])) }; });
  ok(wn.first[0] === '8.19' && wn.sorted, 'What is new: 8.19 first, every version newest first', wn);
  await p.waitForTimeout(1500);
  const pill = await p.evaluate(() => { const c = document.getElementById('wnGuide'); const b = c && c.querySelector('.wn-list li b'); return b ? b.textContent.trim() : null; });
  ok(pill === '8.19', "the Guide's What is new opens on 8.19", pill);
  ok(errs.length === 0, 'no page errors', errs);
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
