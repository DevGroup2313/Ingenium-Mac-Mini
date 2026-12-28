// Cambridge winter nights (modules/r423.js), for her ears before it is released: made exactly as Ingenium makes it (r295's player and kit,
// r363, r403, r404, r411 and r423, her recording written in as build_page.py writes it), its loop played once and a half so the seam can
// be heard, saved as an MP3, with its timings and levels.
//   node render_cambridge.js <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs'); const path = require('path'); const cp = require('child_process');
const OUT = process.argv[2]; fs.mkdirSync(OUT, { recursive: true });
const B = path.join(__dirname, '..', '..', 'build'), MOD = path.join(B, 'modules');
const nj = JSON.parse(fs.readFileSync(path.join(B, 'nature', 'nature.json'), 'utf8')).cambridge;
const mp3 = fs.readFileSync(path.join(B, 'nature', nj.file));
const r423 = fs.readFileSync(path.join(MOD, 'r423.js'), 'utf8').replace('/*ING_CAMBRIDGE*/""', '"' + mp3.toString('base64') + '"');
const page = '<!doctype html><html><head><meta charset="utf-8"></head><body>' + ['r295.js', 'r363.js', 'r403.js', 'r404.js', 'r411.js'].map((m) => fs.readFileSync(path.join(MOD, m), 'utf8')).join('\n') + r423 + '</body></html>';
const HTML = path.join(OUT, '_render.html'); fs.writeFileSync(HTML, page);
(async () => {
  const b = await pw.chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] }); const p = await b.newPage(); const errs = [];
  p.on('pageerror', (e) => errs.push(e.message)); await p.goto('file://' + HTML);
  await p.waitForFunction(() => window.IngNature && IngNature.places().indexOf('cambridge') >= 0, null, { timeout: 60000 });
  console.log('places:', (await p.evaluate(() => IngNature.places())).join(', '));
  const r = await p.evaluate(() => new Promise((res) => { const t0 = performance.now(); IngNature._render('cambridge', (buf) => {
    if (!buf) return res({ err: 'no buffer: ' + window.__natureErr }); const ms = performance.now() - t0, n = buf.length, sr = buf.sampleRate, L = buf.getChannelData(0), R = buf.getChannelData(1);
    let pk = 0, ss = 0, sl = 0, sr2 = 0, slr = 0; for (let i = 0; i < n; i++) { pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i])); ss += L[i] * L[i] + R[i] * R[i]; sl += L[i] * L[i]; sr2 += R[i] * R[i]; slr += L[i] * R[i]; }
    let dsum = 0; for (let i = 1; i < n; i++) dsum += Math.abs(L[i] - L[i - 1]); const seam = Math.abs(L[0] - L[n - 1]) / (dsum / (n - 1));
    const m = Math.floor(n * 1.5), pcm = new Int16Array(m * 2); for (let i = 0; i < m; i++) { const j = i % n; pcm[i * 2] = Math.max(-32767, Math.min(32767, Math.round(L[j] * 32767))); pcm[i * 2 + 1] = Math.max(-32767, Math.min(32767, Math.round(R[j] * 32767))); }
    const u8 = new Uint8Array(pcm.buffer); let s = ''; for (let i = 0; i < u8.length; i += 32768) s += String.fromCharCode.apply(null, u8.subarray(i, i + 32768));
    res({ ms: Math.round(ms), sec: +(n / sr).toFixed(2), sr, peak: +pk.toFixed(3), rms: +(10 * Math.log10(ss / (2 * n))).toFixed(1), corr: +(slr / Math.sqrt(sl * sr2)).toFixed(3), seam: +seam.toFixed(2), pcm: btoa(s) }); }); }));
  if (r.err) { console.log('FAILED', r.err); process.exitCode = 1; }
  else {
    const raw = path.join(OUT, '_cambridge.pcm'); fs.writeFileSync(raw, Buffer.from(r.pcm, 'base64'));
    cp.execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 's16le', '-ar', String(r.sr), '-ac', '2', '-i', raw, '-map_metadata', '-1', '-codec:a', 'libmp3lame', '-b:a', '192k', path.join(OUT, 'cambridge_winter_nights_as_ingenium_plays_it.mp3')]);
    fs.unlinkSync(raw); delete r.pcm;
    console.log('cambridge', JSON.stringify({ made_in_ms: r.ms, loop_s: r.sec, sample_rate: r.sr, peak: r.peak, rms_db: r.rms, left_right_correlation: r.corr, seam: r.seam }));
  }
  console.log('page errors:', errs.length, JSON.stringify(errs.slice(0, 3))); await b.close();
})();
