// Exporte la carte en PDF A3 de 2 pages (recto, verso). Polices de remplacement : Anton = Impact, Courier Prime = Courier New.
// usage : node export-pdf.js [theme=chocolat]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const K = path.resolve(__dirname, '../../.claude/skills/galzin-da/assets/fonts-apercu'), M = path.resolve(__dirname, 'fonts-apercu');
(async () => {
  const th = process.argv[2] || 'chocolat'; const base = path.resolve(__dirname, `galzin-carte-bouillon-${th}`);
  const svg = fs.readFileSync(base + '.svg', 'utf8').replace(/<\?xml[^>]*>/, '');
  const page = x => svg.replace(/width="[\d.]+mm" height="[\d.]+mm" viewBox="[^"]+"/, `width="297mm" height="420mm" viewBox="${x} 0 2970 4200"`);
  const css = `@font-face{font-family:Impact;src:url(file://${K}/anton-latin-400-normal.woff2)}` +
    `@font-face{font-family:"Courier New";font-weight:400;src:url(file://${M}/courier-prime-latin-400-normal.woff2)}` +
    `@font-face{font-family:"Courier New";font-weight:700;src:url(file://${M}/courier-prime-latin-700-normal.woff2)}` +
    '@page{size:297mm 420mm;margin:0}html,body{margin:0}svg{display:block;page-break-after:always}';
  const tmp = base + '.tmp.html';
  fs.writeFileSync(tmp, `<meta charset="utf-8"><style>${css}</style>${page(0)}${page(3270)}`);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  await p.pdf({ path: base + '.pdf', width: '297mm', height: '420mm', printBackground: true, pageRanges: '1-2' });
  fs.unlinkSync(tmp); await b.close();
})();
