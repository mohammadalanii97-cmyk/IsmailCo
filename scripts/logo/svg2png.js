// node svg2png.js in.svg out.png WIDTH [background]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [inp, out, w, bg = 'transparent'] = process.argv.slice(2);
  const svg = fs.readFileSync(inp, 'utf8'); const vb = svg.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
  const W = +w, H = Math.round(W * vb[3] / vb[2]);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.setContent(`<html><body style="margin:0;background:${bg}">${svg.replace('<svg ', `<svg width="${W}" height="${H}" `)}</body></html>`);
  await p.screenshot({ path: out, omitBackground: bg === 'transparent' }); await b.close();
})();
