// node rig/t_839_scriba.js <scriba.html url>
// 8.39: Scriba's screen, after its long voice notes were made to be written properly (build/apps/scriba.html). Checked with made-up
// words only (nothing of hers, no recording): the page opens with no error; Your words holds the tidy choice (on), the speech model
// (Accurate on a computer, Quick to choose) and the key that adds the apps' names, once; Tidy leaves the fillers and a word said
// twice out, keeps the rest of the words, and Undo tidy brings the text back as it was; the words heard twice across a cut are written
// once; a long run of words is set in paragraphs; nothing shows a scroll bar.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2];
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (typeof info === 'string' ? info : JSON.stringify(info)))); }
(async () => {
  const b = await pw.chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 860 }, locale: 'en-US' })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL, { waitUntil: 'load', timeout: 120000 });
  await p.waitForTimeout(1500);
  // Your words
  await p.click('#wordsBtn'); await p.waitForTimeout(400);
  const wp = await p.evaluate(() => {
    const q = id => document.getElementById(id), btns = [...q('wpModel').querySelectorAll('button')];
    return { open: !q('wordsPanel').hidden, tidy: q('tidyChk').checked, tidyLbl: q('tidyLbl').textContent, title: q('wpModelTitle').textContent,
      models: btns.map(x => x.textContent + ':' + x.getAttribute('aria-checked')), names: q('wpNames').textContent };
  });
  console.log('Your words:', JSON.stringify(wp));
  ok(wp.open, 'Your words opens');
  ok(wp.tidy && /^Tidy each new transcript/.test(wp.tidyLbl), 'it holds the tidy choice, on', wp.tidyLbl);
  ok(wp.title === 'Speech model' && wp.models.join() === 'Quick:false,Accurate:true', 'the speech model: Accurate on a computer, Quick to choose', wp.models);
  await p.click('#wpModel button[data-m="quick"]'); await p.waitForTimeout(200);
  const q1 = await p.evaluate(() => ({ kept: localStorage.getItem('scriba_model_v1'), on: document.querySelector('#wpModel button[data-m="quick"]').getAttribute('aria-checked') }));
  ok(q1.kept === 'quick' && q1.on === 'true', 'Quick, chosen, is kept and shown', q1);
  await p.click('#wpModel button[data-m="accurate"]'); await p.waitForTimeout(200);
  await p.evaluate(() => { document.getElementById('wordsList').value = 'Zephyrine'; });
  await p.click('#wpNames'); await p.waitForTimeout(300);
  const n1 = await p.evaluate(() => document.getElementById('wordsList').value.split('\n').filter(Boolean));
  ok(n1.length === 11 && n1[0] === 'Zephyrine' && n1.includes('Phaistos') && n1.includes('Carpe Diem') && !n1.includes('Lector'), 'the apps\' names are added after the words already there', n1);
  await p.click('#wpNames'); await p.waitForTimeout(300);
  const n2 = await p.evaluate(() => ({ n: document.getElementById('wordsList').value.split('\n').filter(Boolean).length, said: document.getElementById('wordsSay').textContent }));
  ok(n2.n === 11 && /already/.test(n2.said), 'pressed again, nothing is added twice', n2);
  await p.click('#wordsDone'); await p.waitForTimeout(300);
  // Tidy, and Undo tidy (made-up words)
  const said = 'um so we we walked down to the river and uh the water was, you know, very cold so we went home';
  await p.evaluate((t) => { const pad = document.getElementById('pad'); pad.textContent = t; pad.dispatchEvent(new Event('input')); }, said);
  await p.click('#tidyBtn'); await p.waitForTimeout(300);
  const t1 = await p.evaluate(() => ({ text: document.getElementById('pad').innerText, key: document.getElementById('tidyBtn').textContent }));
  console.log('tidied:', JSON.stringify(t1.text));
  ok(!/\b(um|uh)\b/i.test(t1.text) && !/\bwe we\b/i.test(t1.text) && !/you know/i.test(t1.text), 'Tidy leaves out um, uh, a filler and a word said twice', t1.text);
  const kept = ['walked', 'down', 'to', 'the', 'river', 'water', 'was', 'very', 'cold', 'went', 'home'];
  ok(kept.every(w => new RegExp('\\b' + w + '\\b', 'i').test(t1.text)), 'Tidy keeps every other word', t1.text);
  ok(/^[A-Z]/.test(t1.text.trim()) && t1.key === 'Undo tidy', 'it starts with a capital, and the key now reads Undo tidy', t1);
  await p.click('#tidyBtn'); await p.waitForTimeout(300);
  const t2 = await p.evaluate(() => ({ text: document.getElementById('pad').innerText, key: document.getElementById('tidyBtn').textContent }));
  ok(t2.text.trim() === said && t2.key === 'Tidy', 'Undo tidy brings the text back as it was', t2);
  // the words heard twice across a cut, written once; a long run of words in paragraphs
  const st = await p.evaluate(() => scribaStitch('and then we walked down to the river', 'down to the river and sat on the bank'));
  ok(st.prev + ' ' + st.next === 'and then we walked down to the river and sat on the bank', 'the words heard twice across a cut are written once', st);
  const paras = await p.evaluate(() => {
    const cues = []; let t = 0;
    for (let i = 0; i < 24; i++) { cues.push({ from: t, to: t + 4, text: 'This is sentence number ' + (i + 1) + ' of a long note about the garden and the weather.', gap: i % 8 === 0 && i ? 2 : 0.2 }); t += 4.3; }
    return scribaParagraphsOf(cues).map(x => x.text.split(/\s+/).length);
  });
  ok(paras.length >= 2 && paras.every(n => n <= 200), 'a long run of words is set in paragraphs', paras);
  // no scroll bar shows
  const bars = await p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => { const s = getComputedStyle(e); return /(auto|scroll)/.test(s.overflowY + s.overflowX) && e.offsetWidth - e.clientWidth > 2 && e.scrollHeight > e.clientHeight; }).map(e => e.id || e.className));
  ok(bars.length === 0, 'no scroll bar shows', bars);
  ok(errs.length === 0, 'the page raised no error', errs.slice(0, 3).join(' | '));
  console.log(`\n${pass} passed, ${fail} failed`);
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error('stopped:', e.message); process.exit(2); });
