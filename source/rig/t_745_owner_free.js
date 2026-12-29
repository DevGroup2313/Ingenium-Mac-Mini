// Ingenium 7.45: the editions other than the master carry none of the owner's own material, read in the whole text of each file, not
// only in what its pages show (rig/t_627_editions reads the pages). Her words (19 November 2026): "I also really want the Full edition
// to be rid of my information and all of my apps and be a real full version of Ingenium but without my Author access and owner
// administrative functions like I have made clear many times."
//   Refused anywhere in the file: her plan (modules/r323.js), her own list of ways of working (r327's HERS), her own
//   devices named as hers, the parts that run in the master alone (Lector's recipe, the Workshop, the Author Studio, Troubleshoot, the
//   Offline Project, her apps' demonstrations and copies, the build library, Ingenium's own rules).
//   Her name: only where authorship, copyright and the licence stand (and the licence's owner keys, which every copy checks against).
//   Reported, not refused: her other apps' names in code that cannot run here (the app library and its seals), for the next pass.
//   node rig/t_745_owner_free.js full=<file> gift=<file> demo=<file>
const fs = require('fs');
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 900))); c ? pass++ : fail++; return !!c; };
const REFUSED = [
  // 9.00: the plan's details are no longer in any code (they are on her device, from her own plan file); the plan module itself, r323, is the
  // master's alone, and its lists of the days, ways and facts written in code before 9.00 must be in no edition
  ['her plan', /IngDPhil|var STEPS=\[\["\d{4}-\d{2}-\d{2}"|var (ROWS|FACTS)=\[\[|var GOAL="/],
  ['her ways of working', /Software that looks and feels alive|From Fabrica, 18 November 2026|The animated, popped-out 3D look and effect/],
  ['her devices', /\b[Yy]our (Mac mini|MacBook|HP laptop|Fire tablet)\b|on the HP laptop/],
  ['the master\'s own parts', /\["p(126|226|227|236|329|246|268|275|258|297|323|345)"\]/],
  // 7.55: the record of Ingenium's security, profiles and design, put into her Ingenium folder (modules/r345.js), the master's alone
  ['the record put into her Ingenium folder', /Ingenium record 0\d · |IngRecord=|R345_RECORD/],
];
const AUTHORSHIP = /Copyright \(c\) 2026 Yannie D\. Forest|Designed and built by Yannie D\. Forest|© 2026 Yannie D\. Forest|&copy; 2026 Yannie D\. Forest|"name": "Yannie D\. Forest"|OWNER="Yannie D\. Forest"|Ingenium belongs to Yannie D\. Forest|\\?"The owner\\?" means Yannie D\. Forest|made by Yannie D\. Forest, its owner under its licence|carries it\. Yannie D\. Forest\./g;
const APPS = /Carpe Diem|The Forge|Inkwell|Offline Project|Lakay/g;
// 8.74 (23 December 2026): every line of her own list of ways of working, read from modules/r327.js itself (HERS and LATER), not three
// of them: in 8.73 ten of its lines travelled in the language files into the full, gift and demo editions. A line found is named by its
// first three words only, so this check never repeats her list
const WAYS = (() => {
  try {
    const src = fs.readFileSync(require('path').join(__dirname, '..', 'build', 'modules', 'r327.js'), 'utf8');
    const grab = (name, at) => {
      const i = src.indexOf('var ' + name + '='); if (i < 0) return [];
      const body = src.slice(i + name.length + 5, src.indexOf('];', i) + 1).replace(/\/\*[\s\S]*?\*\//g, '');
      return JSON.parse(body).map(r => String(r[at]).replace(/\s+/g, ' ').trim());
    };
    // a line that is also, word for word, in a line of What is new (modules/r222.js) is the app's own public text, not hers alone:
    // one line of her list opens the What is new line of 7.53, which every edition has carried since 7.53
    let wn = ''; try { wn = fs.readFileSync(require('path').join(__dirname, '..', 'build', 'modules', 'r222.js'), 'utf8'); } catch (e) {}
    return [...new Set(grab('HERS', 0).concat(grab('LATER', 1)))].filter(t => t.length >= 12 && !wn.includes(t) && !wn.includes(JSON.stringify(t).slice(1, -1)));
  } catch (e) { return null; }
})();
// 9.00: OWNER_PLAN names the owner's own plan file, kept outside every repository. Each of its lines of 20 letters or more must be in
// no page given, the master's included (master=ingenium.html may be given for this alone: the master's own parts are not refused in it).
const PLAN = (() => { const f = process.env.OWNER_PLAN; if (!f) return null; const out = []; const walk = v => { if (typeof v === 'string') { if (v.length >= 20 && !/^\d{4}-/.test(v)) out.push(v); }
  else if (Array.isArray(v)) v.forEach(walk); else if (v && typeof v === 'object') Object.keys(v).filter(k => k !== 'about').forEach(k => walk(v[k])); };
  walk(JSON.parse(fs.readFileSync(f, 'utf8'))); return [...new Set(out)]; })();
for (const pair of process.argv.slice(2)) {
  const [ed, file] = pair.split('='); const s = fs.readFileSync(file, 'utf8');
  if (PLAN) { const found = PLAN.filter(t => s.includes(t) || s.includes(JSON.stringify(t).slice(1, -1)));
    ok(found.length === 0, ed + ': none of the ' + PLAN.length + ' lines of her own plan file', found.length + ' found'); }
  else console.log('NOTE ' + ed + ': no OWNER_PLAN given, so her plan file\'s own lines were not looked for');
  if (ed === 'master') continue;
  const edv = (/var ING_EDITION="([a-z]+)"/.exec(s) || [])[1];
  ok(edv === ed, ed + ': the file is the ' + ed + ' edition', edv);
  for (const [what, re0] of REFUSED) {
    // 7.83: Troubleshoot (p329) is the full edition's too, at her word; the rest of the master's parts stay refused there
    const re = ed === 'full' && /p\(126/.test(re0.source) ? new RegExp(re0.source.replace('|329', '')) : re0;
    const g = new RegExp(re.source, 'g'); const hits = []; let m;
    while ((m = g.exec(s)) && hits.length < 6) hits.push(s.slice(Math.max(0, m.index - 60), m.index + 60).replace(/\s+/g, ' '));
    ok(hits.length === 0, ed + ': none of ' + what, hits);
  }
  if (WAYS && WAYS.length) {
    const found = WAYS.filter(t => s.includes(t) || s.includes(JSON.stringify(t).slice(1, -1)));
    ok(found.length === 0, ed + ': none of the ' + WAYS.length + ' lines of her own list of ways of working',
      found.map(t => t.split(' ').slice(0, 3).join(' ') + ' …'));
  } else ok(false, ed + ': her own list of ways of working could be read from modules/r327.js');
  const rest = s.replace(AUTHORSHIP, ''); const names = []; const g = /Yannie|D\. Forest/g; let m;
  while ((m = g.exec(rest)) && names.length < 6) names.push(rest.slice(Math.max(0, m.index - 70), m.index + 50).replace(/\s+/g, ' '));
  ok(names.length === 0, ed + ': her name only where authorship, copyright and the licence stand', names);
  const apps = (s.match(APPS) || []).length;
  console.log('NOTE ' + ed + ': her other apps\' names in code that cannot run in this edition: ' + apps);
}
console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
