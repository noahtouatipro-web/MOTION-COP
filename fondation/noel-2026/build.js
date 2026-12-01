// Post de fêtes Fondation Galzin — codes de la DA Galzin (vagues, Impact XXL, Eroika Slab + tirets,
// photos détourées qui débordent) dans la palette Fondation.
// usage : node build.js [--x2]
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '../..');
const F = path.join(ROOT, '.claude/skills/galzin-da/assets/fonts-apercu');
const LOGO = path.join(ROOT, '.claude/skills/fondation-galzin-da/logo/logo-fondation-galzin.png');
const IMG = {
  brioche: 'videos/galzin-affiches/assets/img/brioche.png',
  chocolat: 'affichettes/boissons-folliet/images/chocolat-chaud.png',
  baba: 'videos/galzin-affiches/assets/img/baba.png',
};
const C = { brun: '#4A2716', brunFonce: '#341A0D', creme: '#FBF6EC', or: '#F6B331', vert: '#8DB43A', vertFonce: '#5E7F25', vertTendre: '#C9DB9E' };
const W = 1080, H = 1350;
const u = (p) => 'file://' + encodeURI(path.isAbsolute(p) ? p : path.join(ROOT, p));

// pseudo-aléatoire déterministe
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// branche de sapin : tige courbe + aiguilles
function branche(x, y, len, angle, flip = 1) {
  let s = '';
  const n = Math.round(len / 9);
  for (let i = 2; i < n; i++) {
    const t = i / n, px = t * len, py = flip * 46 * t * t;
    const L = 78 * (1 - t * 0.55);
    for (const sg of [-1, 1]) {
      const a = (sg * (52 + rnd() * 10)) * Math.PI / 180;
      const col = rnd() > 0.5 ? C.vertFonce : C.vert;
      s += `<path d="M${px.toFixed(1)} ${py.toFixed(1)}l${(Math.cos(a) * L).toFixed(1)} ${(Math.sin(a) * L).toFixed(1)}" stroke="${col}" stroke-width="7" stroke-linecap="round"/>`;
    }
  }
  s += `<path d="M0 0Q${len / 2} 0 ${len} ${flip * 46}" fill="none" stroke="${C.vertFonce}" stroke-width="9" stroke-linecap="round"/>`;
  return `<g transform="translate(${x} ${y}) rotate(${angle})">${s}</g>`;
}
const etoile = (x, y, r, fill, o = 1) => { const k = r * 0.2; return `<path transform="translate(${x} ${y})" fill="${fill}" opacity="${o}" d="M0 ${-r}Q${k} ${-k} ${r} 0Q${k} ${k} 0 ${r}Q${-k} ${k} ${-r} 0Q${-k} ${-k} 0 ${-r}Z"/>`; };
const boule = (x, y, r, fil) => `<path d="M${x} ${y - r - fil}V${y - r}" stroke="${C.or}" stroke-width="3"/><circle cx="${x}" cy="${y}" r="${r}" fill="${C.or}"/><ellipse cx="${x - r * 0.35}" cy="${y - r * 0.35}" rx="${r * 0.28}" ry="${r * 0.18}" fill="${C.creme}" opacity=".75" transform="rotate(-35 ${x - r * 0.35} ${y - r * 0.35})"/>`;
const tirets = (cx, cy, sg, k) => `<g fill="none" stroke="${C.or}" stroke-width="${10 * k}" stroke-linecap="round"><path d="M${cx} ${cy - 26 * k}l${sg * 58 * k} ${-26 * k}"/><path d="M${cx} ${cy}l${sg * 78 * k} 0"/><path d="M${cx} ${cy + 26 * k}l${sg * 58 * k} ${26 * k}"/></g>`;

const neige = Array.from({ length: 46 }, () => { const x = rnd() * W, y = rnd() < 0.5 ? rnd() * 230 : 1130 + rnd() * 110; return `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${(2 + rnd() * 4).toFixed(1)}" fill="${C.creme}" opacity="${(0.25 + rnd() * 0.45).toFixed(2)}"/>`; }).join('');

const logo = fs.existsSync(LOGO)
  ? `<image href="${u(LOGO)}" x="48" y="42" width="196" height="196"/>`
  : `<circle cx="146" cy="140" r="98" fill="#fff" stroke="${C.vert}" stroke-width="4" stroke-dasharray="10 8"/><text x="146" y="134" text-anchor="middle" font-family="Inter,sans-serif" font-size="22" fill="${C.brun}">LOGO</text><text x="146" y="162" text-anchor="middle" font-family="Inter,sans-serif" font-size="18" fill="${C.brun}">Fondation (à déposer)</text>`;

const haut = 'M0 575C170 525 330 600 540 565C760 528 900 520 1080 560';
const bas = 'M0 1085C200 1135 380 1050 600 1090C800 1126 950 1075 1080 1040';
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
<defs>
  <radialGradient id="halo" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="${C.creme}"/></radialGradient>
  <filter id="ombre" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="${C.brunFonce}" flood-opacity=".35"/></filter>
</defs>
<g id="FOND"><rect width="${W}" height="${H}" fill="${C.brun}"/>${neige}</g>
<g id="VAGUES">
  <path fill="${C.vertTendre}" d="${haut.replace('M0 575', 'M0 551').replace('C170 525 330 600 540 565C760 528 900 520 1080 560', 'C170 501 330 576 540 541C760 504 900 496 1080 536')}V1120H0Z"/>
  <path fill="url(#halo)" d="${haut}V1040${'C950 1075 800 1126 600 1090C380 1050 200 1135 0 1085'}Z"/>
  <path fill="none" stroke="${C.or}" stroke-width="7" d="${bas.replace(/(\d+)(?=[C ]|$)/g, (m) => m)}" transform="translate(0 22)"/>
  <path fill="${C.brun}" d="${bas}V${H}H0Z" transform="translate(0 38)"/>
</g>
<g id="DECOR">
  ${branche(-30, 655, 400, 14, 1)}${branche(-40, 715, 330, 38, -1)}
  ${branche(1110, 640, 400, 166, -1)}${branche(1120, 700, 320, 142, 1)}
  ${boule(58, 850, 24, 60)}${boule(952, 760, 22, 60)}${boule(1010, 850, 15, 40)}
  ${etoile(990, 130, 30, C.or)}${etoile(905, 70, 15, C.or, .9)}${etoile(820, 170, 12, C.or, .8)}${etoile(1000, 1190, 22, C.or)}${etoile(70, 1215, 16, C.or, .9)}
</g>
<g id="PHOTOS" filter="url(#ombre)">
  <image href="${u(IMG.chocolat)}" x="72" y="668" width="330" height="409"/>
  <image href="${u(IMG.baba)}" x="716" y="800" width="340" height="280"/>
  <image href="${u(IMG.brioche)}" x="262" y="560" width="590" height="533"/>
</g>
<g id="TEXTES">
  <text x="282" y="124" font-family="FG Slab" font-style="italic" font-weight="700" font-size="56" fill="${C.creme}">La Fondation Galzin</text>
  <text x="282" y="192" font-family="FG Slab" font-style="italic" font-weight="700" font-size="56" fill="${C.creme}">vous souhaite</text>
  <text x="540" y="368" text-anchor="middle" font-family="FG Titre" font-size="121" fill="${C.creme}" textLength="984" lengthAdjust="spacingAndGlyphs">DE MERVEILLEUSES FÊTES</text>
  <text x="540" y="476" text-anchor="middle" font-family="FG Slab" font-weight="700" font-size="98" fill="${C.or}">de fin d’année</text>
  ${tirets(182, 446, -1, 1)}${tirets(898, 446, 1, 1)}
  <text x="540" y="1218" text-anchor="middle" font-family="FG Slab" font-style="italic" font-weight="700" font-size="43" fill="${C.creme}">Merci à celles et ceux qui font vivre l’Aveyron</text>
</g>
<g id="LOGO_MENTIONS">
  ${logo}
  <path d="M70 1262H1010" stroke="${C.creme}" stroke-width="2" opacity=".6"/>
  <text x="70" y="1306" font-family="FG Titre" font-size="24" letter-spacing="1.5" fill="${C.creme}">FONDATION GALZIN</text>
  <circle cx="556" cy="1297" r="7" fill="${C.vert}"/>
  <text x="1010" y="1306" text-anchor="end" font-family="FG Titre" font-size="24" letter-spacing="1.5" fill="${C.creme}">SOUS L’ÉGIDE DE LA FONDATION DE FRANCE</text>
</g>
</svg>`;

const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:"FG Titre";src:local("Impact"),url("${u(path.join(F, 'anton-latin-400-normal.woff2'))}")}
@font-face{font-family:"FG Slab";font-weight:700;font-style:normal;src:local("Eroika Slab Bold"),url("${u(path.join(F, 'zilla-slab-latin-700-normal.woff2'))}")}
@font-face{font-family:"FG Slab";font-weight:700;font-style:italic;src:local("Eroika Slab Bold Italic"),url("${u(path.join(F, 'zilla-slab-latin-700-italic.woff2'))}")}
body{margin:0}svg{display:block}</style>${svg}`;

(async () => {
  const x2 = process.argv.includes('--x2');
  const out = path.join(__dirname, 'fondation_noel-2026_voeux_v02.png');
  const tmp = path.join(__dirname, '.tmp.html');
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: x2 ? 2 : 1 });
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: out }); await b.close(); fs.unlinkSync(tmp);
  console.log('✓ ' + out + (fs.existsSync(LOGO) ? '' : '\n⚠ logo Fondation manquant (emplacement en pointillés)'));
})();
