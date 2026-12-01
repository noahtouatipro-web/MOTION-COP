// Aperçu PNG d'un SVG Galzin Noël (Bebas Neue, Crimson Pro, Dancing Script chargées en local).
// usage : node apercu-noel.js fichier.svg sortie.png [largeurPx=1400]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const F = path.resolve(__dirname, '../../videos/galzin-baguette/assets/fonts');
(async () => {
  const [file, out, pw = '1400'] = process.argv.slice(2);
  let svg = fs.readFileSync(file, 'utf8').replace(/<\?xml[^>]*>/, '');
  const m = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/); const w = +pw, h = Math.round(w * m[2] / m[1]);
  svg = svg.replace(/width="[\d.]+mm" height="[\d.]+mm"/, `width="${w}" height="${h}"`);
  const ff = (fam, st, wt, f) => `@font-face{font-family:"${fam}";font-style:${st};font-weight:${wt};src:url(file://${F}/${f})}`;
  const css = ff('Bebas Neue', 'normal', '400', 'bebas-neue-latin-400-normal.woff2') +
    ff('Crimson Pro', 'normal', '400 700', 'crimson-pro-latin-700-normal.woff2') +
    ff('Crimson Pro', 'italic', '400 700', 'crimson-pro-latin-600-italic.woff2') +
    ff('Dancing Script', 'normal', '400 700', 'dancing-script-latin-700-normal.woff2');
  const tmp = path.resolve(out + '.html');
  fs.writeFileSync(tmp, `<meta charset="utf-8"><style>${css}body{margin:0}</style>${svg}`);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + tmp); await p.waitForTimeout(900); await p.screenshot({ path: out });
  fs.unlinkSync(tmp); await b.close();
})();
