// Aperçu PNG (Anton = Impact, Courier Prime = Courier New, Zilla Slab = Eroika Slab). usage : node apercu.js fichier.svg sortie.png [largeurPx]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const K = path.resolve(__dirname, '../../.claude/skills/galzin-da/assets/fonts-apercu'), M = path.resolve(__dirname, 'fonts-apercu');
(async () => {
  const [file, out, pw = '1000'] = process.argv.slice(2);
  let svg = fs.readFileSync(file, 'utf8').replace(/<\?xml[^>]*>/, '');
  const m = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/); const w = +pw, h = Math.round(w * m[2] / m[1]);
  svg = svg.replace(/width="[\d.]+mm" height="[\d.]+mm"/, `width="${w}" height="${h}"`);
  const css = `@font-face{font-family:Impact;src:url(file://${K}/anton-latin-400-normal.woff2)}` +
    `@font-face{font-family:"Courier New";font-weight:400;src:url(file://${M}/courier-prime-latin-400-normal.woff2)}` +
    `@font-face{font-family:"Courier New";font-weight:700;src:url(file://${M}/courier-prime-latin-700-normal.woff2)}` +
    ['normal', 'italic'].map(i => [400, 700].map(w => `@font-face{font-family:"Eroika Slab";font-style:${i};font-weight:${w};src:url(file://${K}/zilla-slab-latin-700-${i}.woff2)}`).join('')).join('');
  const tmp = path.resolve(out + '.html');
  fs.writeFileSync(tmp, `<meta charset="utf-8"><style>${css}body{margin:0}</style>${svg}`);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600); await p.screenshot({ path: out });
  fs.unlinkSync(tmp); await b.close();
})();
