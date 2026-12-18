const pw = require('/opt/node-tools/node_modules/playwright');
const C = {
  a: '<path d="M2.5 21L10.6 3.5h1.1L5.4 21zM21.5 21L13.4 3.5h-1.1L18.6 21z"/><path d="M11.55 4.6h.9l.15 2.1h-1.2zM11.3 9h1.4l.25 3.1h-1.9zM11 14.5h2l.35 4.9h-2.7z"/>',
  b: '<path d="M2 21L10.4 3h3.2L22 21h-7.1l-.6-3.4h-4.6L9.1 21zM10.3 15.3h3.4l-.5-3h-2.4zM10.9 10.6h2.2l-.4-2.3h-1.4z"/>',
  c: '<path d="M10.8 2.6h2.4l7.8 18.4H3zM11.4 6.2l-.5 3h2.2l-.5-3zM10.6 11.1l-.6 3.6h4l-.6-3.6zM9.8 16.6l-.7 4.4h5.8l-.7-4.4z" fill-rule="evenodd"/>',
};
(async () => {
  const b = await pw.chromium.launch();
  const p = await b.newPage({ viewport: { width: 420, height: 140 }, deviceScaleFactor: 2 });
  const cell = (k, col, bg) => `<div style="display:inline-flex;flex-direction:column;align-items:center;margin:6px;padding:10px;background:${bg};border-radius:10px"><svg viewBox="0 0 24 24" width="26" height="26" style="fill:${col}">${C[k]}</svg><svg viewBox="0 0 24 24" width="64" height="64" style="fill:${col}">${C[k]}</svg><span style="font:12px sans-serif;color:${col}">${k}</span></div>`;
  let h = '';
  for (const k of Object.keys(C)) h += cell(k, '#2c5f9f', '#f3ead8');
  for (const k of Object.keys(C)) h += cell(k, '#dcae52', '#171e2d');
  await p.setContent(`<body style="margin:0;background:#888">${h}</body>`);
  await p.screenshot({ path: process.argv[2], fullPage: true });
  await b.close();
})();
