// Render the company profiles to PDF (and optional PNG previews).
// Usage: node company/profiles/render.js [ismailco|ismailiya ...] [--preview DIR]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const args = process.argv.slice(2);
const pi = args.indexOf('--preview');
const previewDir = pi >= 0 ? args[pi + 1] : null;
const names = args.filter((a, i) => !a.startsWith('--') && i !== pi + 1);
const targets = names.length ? names : ['ismailco', 'ismailiya'];
const outNames = { ismailco: 'Ismailco_Company_Profile.pdf', ismailiya: 'Ismailiya_Group_Company_Profile.pdf' };

(async () => {
  const browser = await chromium.launch();
  for (const t of targets) {
    const html = path.join(__dirname, t, 'index.html');
    const page = await browser.newPage();
    await page.goto('file://' + html, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    const out = path.join(__dirname, outNames[t]);
    await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
    console.log('PDF', out);
    if (previewDir) {
      fs.mkdirSync(previewDir, { recursive: true });
      await page.setViewportSize({ width: 794, height: 1123 });
      await page.emulateMedia({ media: 'print' });
      const pages = await page.$$('.page');
      for (let i = 0; i < pages.length; i++) {
        await pages[i].screenshot({ path: path.join(previewDir, `${t}-${String(i + 1).padStart(2, '0')}.png`) });
      }
    }
    await page.close();
  }
  await browser.close();
})();
