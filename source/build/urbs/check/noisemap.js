// draw the cloud noise's four channels flat, from clouds.js, to a PNG (node, no browser)
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8').replace(/export /g, '');
const m = {}; new Function('m', src + '\nm.cloudNoise = cloudNoise;')(m);
const { data, size: N } = m.cloudNoise();
const out = process.argv[3];
// write a PGM per channel side by side (4N x N)
const W = 4 * N, H = N, buf = Buffer.alloc(W * H);
for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) for (let c = 0; c < 4; c++) buf[y * W + c * N + x] = data[4 * (y * N + x) + c];
fs.writeFileSync(out, Buffer.concat([Buffer.from(`P5 ${W} ${H} 255\n`), buf]));
let s = [0, 0, 0, 0]; for (let i = 0; i < N * N; i++) for (let c = 0; c < 4; c++) s[c] += data[4 * i + c];
console.log('means', s.map(v => (v / N / N / 255).toFixed(3)).join(' '));
