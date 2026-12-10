// Exporte le flyer en PDF A4 vectoriel (polices de remplacement : Anton = Impact, Zilla Slab = Eroika Slab).
// usage : node export-pdf.js
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const F = path.resolve(__dirname, '../../.claude/skills/galzin-da/assets/fonts-apercu');
(async () => {
  const ff = (st, wt, f) => `@font-face{font-family:"Eroika Slab";font-style:${st};font-weight:${wt};src:url(file://${F}/${f})}`;
  const css = `@font-face{font-family:Impact;src:url(file://${F}/anton-latin-400-normal.woff2)}` +
    ff('normal', 400, 'zilla-slab-latin-700-normal.woff2') + ff('normal', 700, 'zilla-slab-latin-700-normal.woff2') +
    ff('italic', 400, 'zilla-slab-latin-700-italic.woff2') + ff('italic', 700, 'zilla-slab-latin-700-italic.woff2') +
    '@page{size:210mm 297mm;margin:0}html,body{margin:0}svg{display:block;width:210mm;height:297mm}';
  const b = await chromium.launch(); const p = await b.newPage();
  for (const n of ['A4', 'A4-piste-2-chocolat', 'A4-piste-3-vedette']) {
    const base = path.resolve(__dirname, `galzin-flyer-buches-noel-palavas-${n}`);
    const svg = fs.readFileSync(base + '.svg', 'utf8').replace(/<\?xml[^>]*>/, '');
    const tmp = base + '.tmp.html';
    fs.writeFileSync(tmp, `<meta charset="utf-8"><style>${css}</style>${svg}`);
    await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.pdf({ path: base + '.pdf', width: '210mm', height: '297mm', printBackground: true, pageRanges: '1' });
    fs.unlinkSync(tmp);
  }
  await b.close();
})();
