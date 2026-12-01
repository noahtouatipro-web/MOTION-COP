// Post de fêtes Fondation Galzin — DA de la brochure mécénat 2026-2027 :
// fond crème, arche sable, accroche manuscrite verte, titre Impact brun, feuilles, cartes arrondies,
// vraies photos de projets soutenus (recadrées depuis la brochure).
// usage : node build.js [--x2]
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const SKILL = path.resolve(__dirname, '../../.claude/skills/fondation-galzin-da');
const F = path.join(SKILL, 'assets/fonts-apercu');
const PH = path.join(SKILL, 'photos/brochure-2026');
const u = (p) => 'file://' + encodeURI(p);
const C = { brun: '#4A2716', creme: '#FDF7EA', sable: '#FDE7B8', or: '#F6B331', vert: '#8DB43A', vertFonce: '#5E7F25', vertPale: '#C9DB9E', carte: '#E4EBC2' };
const W = 1080, H = 1350;

const photos = [
  ['myriade-repas', 'Myriade · Millau', 'center'],
  ['strass-noel', 'STRASS · © STRASS', 'center 40%'],
  ['abeille-ecoliers', 'L’Abeille de l’Aveyron', 'center'],
  ['herisson', 'Centre de sauvegarde', 'center'],
  ['abbaye-sylvanes', 'Abbaye de Sylvanès', 'center'],
  ['myriade-cuisine', 'Ateliers cuisine', 'center'],
];
const feuille = (x, y, L, rot, col, o = 1) => `<svg style="position:absolute;left:${x}px;top:${y}px;transform:rotate(${rot}deg);opacity:${o}" width="${L}" height="${L * 0.62}" viewBox="0 0 100 62"><path fill="${col}" d="M0 31C22 -8 70 -6 100 31C70 68 22 70 0 31Z"/><path fill="${C.creme}" d="M12 31L76 28.2L76 33.8Z"/></svg>`;
const etoile = (x, y, r) => `<svg style="position:absolute;left:${x - r}px;top:${y - r}px" width="${2 * r}" height="${2 * r}" viewBox="-10 -10 20 20"><path fill="${C.or}" d="M0 -10Q2 -2 10 0Q2 2 0 10Q-2 2 -10 0Q-2 -2 0 -10Z"/></svg>`;

const html = `<!doctype html><html lang="fr"><meta charset="utf-8"><style>
@font-face{font-family:"FG Titre";src:local("Impact"),url("${u(F + '/anton-latin-400-normal.woff2')}")}
@font-face{font-family:"FG Script";src:url("${u(F + '/kaushan-script-latin-400-normal.woff2')}")}
@font-face{font-family:"Lato";font-weight:400;src:url("${u(F + '/lato-latin-400-normal.woff2')}")}
@font-face{font-family:"Lato";font-weight:700;src:url("${u(F + '/lato-latin-700-normal.woff2')}")}
@font-face{font-family:"Lato";font-weight:900;src:url("${u(F + '/lato-latin-900-normal.woff2')}")}
*{box-sizing:border-box;margin:0;padding:0}
body{width:${W}px;height:${H}px;position:relative;overflow:hidden;background:${C.creme};color:${C.brun};font-family:Lato,sans-serif}
.arche{position:absolute;left:-190px;top:-760px;width:${W + 380}px;height:1085px;border-radius:50%;background:${C.sable}}
.logo{position:absolute;left:60px;top:46px;width:236px;height:236px}
.rub{position:absolute;right:70px;top:74px;font-weight:900;font-size:21px;letter-spacing:.2em;color:${C.vertFonce};text-align:right;line-height:1.6}
.rub b{color:${C.brun};font-weight:900}
.script{position:absolute;left:0;right:0;top:318px;text-align:center;font-family:"FG Script";font-size:70px;color:${C.vertFonce};line-height:1}
h1{position:absolute;left:0;right:0;top:412px;text-align:center;font-family:"FG Titre";font-weight:400;text-transform:uppercase;font-size:100px;line-height:1.2;letter-spacing:.002em}
h1 span{display:block}
.grille{position:absolute;left:70px;top:690px;width:940px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tuile{position:relative;height:196px;border-radius:20px;overflow:hidden;background:${C.sable}}
.tuile img{width:100%;height:100%;object-fit:cover;display:block}
.tuile span{position:absolute;left:10px;bottom:10px;background:${C.creme};border-radius:999px;padding:5px 13px 6px;font-weight:700;font-size:16px;line-height:1}
.merci{position:absolute;left:70px;right:70px;top:1124px;height:116px;border-radius:22px;background:${C.brun};color:${C.creme};display:flex;align-items:center;gap:26px;padding:0 34px}
.merci b{font-family:"FG Titre";font-weight:400;font-size:62px;color:${C.or};line-height:1;padding-top:4px}
.merci p{font-size:30px;line-height:1.3}
.pied{position:absolute;left:70px;right:70px;bottom:44px;border-top:2px solid ${C.brun};padding-top:14px;display:flex;justify-content:space-between;font-weight:900;font-size:19px;letter-spacing:.14em}
.pied i{display:inline-block;width:12px;height:12px;border-radius:50%;background:${C.vert};margin-right:10px}
</style><body>
<div class="arche"></div>
${feuille(905, 205, 250, -58, C.vertPale, .75)}${feuille(-70, 560, 190, 48, C.vert)}${feuille(985, 590, 120, -40, C.vertPale)}
${etoile(360, 76, 20)}${etoile(432, 140, 11)}${etoile(330, 236, 9)}${etoile(1012, 420, 14)}${etoile(72, 420, 12)}
<img class="logo" src="${u(SKILL + '/logo/logo-fondation-galzin.png')}" alt="Fondation Galzin">
<div class="rub"><b>JOYEUSES FÊTES</b><br>SANTÉ · ENVIRONNEMENT<br>SOLIDARITÉ · CULTURE</div>
<p class="script">Toute la fondation vous souhaite</p>
<h1><span>de merveilleuses fêtes</span><span>de fin d’année</span></h1>
<div class="grille">${photos.map(([f, l, pos]) => `<div class="tuile"><img src="${u(PH + '/' + f + '.jpg')}" style="object-position:${pos}"><span>${l}</span></div>`).join('')}</div>
<div class="merci"><b>MERCI&nbsp;!</b><p>À celles et ceux qui font vivre l’Aveyron à nos côtés.</p></div>
<div class="pied"><span>FONDATION GALZIN</span><span><i></i>SOUS L’ÉGIDE DE LA FONDATION DE FRANCE</span></div>
</body></html>`;

(async () => {
  const out = path.join(__dirname, 'fondation_noel-2026_voeux_v04.png');
  const tmp = path.join(__dirname, '.tmp.html');
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: process.argv.includes('--x2') ? 2 : 1 });
  await p.goto('file://' + tmp); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: out }); await b.close(); fs.unlinkSync(tmp);
  console.log('✓ ' + out);
})();
