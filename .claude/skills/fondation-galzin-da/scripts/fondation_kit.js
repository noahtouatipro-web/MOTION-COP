#!/usr/bin/env node
// Kit graphiste Fondation Galzin — rend les 4 gabarits (A éditorial, B plein cadre, C mosaïque, D chiffre clé)
// en PNG 1080×1350 à partir d'un fichier JSON.
//
//   node fondation_kit.js carrousel.json [dossier_sortie] [--x2] [--html]
//
// carrousel.json : { "projet": "myriade", "version": 1, "visuels": [ { "gabarit": "A", ... }, ... ] }
// Les chemins de photos sont relatifs au fichier JSON. Voir exemples/carrousel-exemple.json.
// Nécessite Playwright + Chromium.
const fs = require('fs');
const path = require('path');

const SKILL = path.resolve(__dirname, '..');
const FONTS = path.join(SKILL, 'assets/fonts-apercu');
const LOGO = path.join(SKILL, 'logo/logo-fondation-galzin.png');

const C = {
  brun: '#4A2716', creme: '#FBF6EC', or: '#F6B331', vert: '#8DB43A',
  vertFonce: '#5E7F25', vertTendre: '#C9DB9E', blanc: '#FFFFFF',
};
const W = 1080, H = 1350, M = 70, R = 20;

const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const txt = (s) => esc(s).replace(/\n/g, '<br>');
const url = (p) => 'file://' + encodeURI(p);

const warnings = [];
const warn = (m) => { if (!warnings.includes(m)) warnings.push(m); };

function css() {
  const local = (names) => names.map((n) => `local("${n}")`).join(',');
  return `
@font-face{font-family:"FG Titre";src:${local(['Impact'])},url("${url(path.join(FONTS, 'anton-latin-400-normal.woff2'))}")}
@font-face{font-family:"FG Accroche";font-style:italic;src:${local(['Eroika Slab Bold Italic', 'EroikaSlab-BoldItalic', 'Eroika Bold Italic', 'Eroika Italic'])},url("${url(path.join(FONTS, 'fraunces-latin-600-italic.woff2'))}")}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${W}px;height:${H}px;overflow:hidden}
body{position:relative;color:${C.brun};font-family:"DM Sans","Inter",sans-serif;-webkit-font-smoothing:antialiased}
.titre{font-family:"FG Titre";text-transform:uppercase;line-height:.98;letter-spacing:-.005em;font-weight:400}
.label{font-family:"FG Titre";text-transform:uppercase;letter-spacing:.06em;font-weight:400}
.accroche{font-family:"FG Accroche";font-style:italic;line-height:1.22}
.courant{font-size:32px;line-height:1.35}
.logo{position:absolute;left:${M}px;top:${M}px;width:195px;height:195px;border-radius:50%;z-index:5}
img.logo{object-fit:contain}
div.logo{background:${C.blanc};border:3px dashed ${C.vert};display:flex;align-items:center;justify-content:center;text-align:center;font-size:20px;line-height:1.2;color:${C.brun}}
.photo{border-radius:${R}px;overflow:hidden;position:relative;background:#E7DCC8}
.photo img{width:100%;height:100%;object-fit:cover;display:block}
.photo.vide{border:3px dashed ${C.brun};display:flex;align-items:center;justify-content:center;font-size:24px;text-align:center;padding:20px;color:${C.brun}}
.credit{position:absolute;right:14px;bottom:10px;font-size:18px;color:${C.blanc};text-shadow:0 1px 3px rgba(74,39,22,.8)}
.fleche{position:absolute;right:${M}px;bottom:${M}px;width:84px;height:84px;border-radius:50%;background:${C.or};display:flex;align-items:center;justify-content:center}
`;
}

function logo() {
  if (fs.existsSync(LOGO)) return `<img class="logo" src="${url(LOGO)}" alt="Fondation Galzin">`;
  warn('LOGO MANQUANT : déposer logo/logo-fondation-galzin.png dans le skill — emplacement en pointillés à la place (ne pas publier).');
  return `<div class="logo">LOGO<br>Fondation Galzin<br>(à déposer)</div>`;
}

function photo(p, base, style, credit, pos) {
  const abs = p ? path.resolve(base, p) : null;
  if (abs && fs.existsSync(abs)) {
    return `<div class="photo" style="${style}"><img src="${url(abs)}" style="object-position:${pos || 'center'}">${credit ? `<span class="credit">${esc(credit)}</span>` : ''}</div>`;
  }
  warn(`PHOTO MANQUANTE : ${p || '(non renseignée)'} — bloc vide à la place (ne pas publier).`);
  return `<div class="photo vide" style="${style}">PHOTO À FOURNIR${p ? '<br>' + esc(p) : ''}</div>`;
}

const fleche = () => `<div class="fleche"><svg width="38" height="38" viewBox="0 0 38 38" fill="none" stroke="${C.brun}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 19h26M21 8l11 11-11 11"/></svg></div>`;

const G = {
  // A · Éditorial — 1er visuel d'un carrousel « projet soutenu »
  A(v, base) {
    return `<body style="background:${C.creme}">
${logo()}
<div style="position:absolute;right:${M}px;top:${M}px;height:195px;display:flex;flex-direction:column;align-items:flex-end;justify-content:center;gap:16px">
  <div class="label" style="background:${C.or};font-size:28px;padding:12px 28px 10px;border-radius:999px">${txt(v.pastille || 'Projet soutenu')}</div>
  <div class="accroche" style="font-size:36px">${txt(v.lieu)}</div>
</div>
<div style="position:absolute;left:${M}px;right:${M}px;top:${M + 195 + 32}px;bottom:${M + 44}px;display:flex;flex-direction:column">
  <div style="flex:1;min-height:0;position:relative">
    ${photo(v.photo, base, 'position:absolute;inset:0', v.credit, v.cadrage)}
    ${v.theme ? `<div class="accroche" style="position:absolute;left:22px;bottom:22px;background:${C.brun};color:${C.creme};font-size:30px;padding:10px 22px;border-radius:12px">${txt(v.theme)}</div>` : ''}
  </div>
  <h1 class="titre" data-fit="2" style="font-size:108px;margin-top:30px">${txt(v.titre)}</h1>
  <p class="accroche" data-fit="2" style="font-size:44px;margin-top:14px">${txt(v.accroche)}</p>
</div>
<div class="label" style="position:absolute;left:${M}px;right:${M}px;bottom:${M - 34}px;height:58px;border-top:2px solid ${C.brun};display:flex;align-items:flex-end;justify-content:space-between;font-size:24px">
  <span>Fondation Galzin</span>
  <span><span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:${C.vert};margin-right:10px"></span>Sous l'égide de la Fondation de France</span>
</div>
</body>`;
  },

  // B · Plein cadre — storytelling
  B(v, base) {
    const hp = Math.round(H * 0.6);
    return `<body style="background:${C.brun}">
${photo(v.photo, base, `position:absolute;left:0;top:0;width:${W}px;height:${hp}px;border-radius:0`, v.credit, v.cadrage)}
${logo()}
<div style="position:absolute;left:0;right:0;top:${hp}px;bottom:0;background:${C.brun};color:${C.creme};padding:46px ${M}px ${M}px">
  <p class="accroche" style="font-size:44px;color:${C.or}">${txt(v.accroche)}</p>
  <h1 class="titre" data-fit="3" style="font-size:96px;margin-top:14px">${txt(v.titre)}</h1>
  <p class="courant" data-fit="2" style="margin-top:20px;padding-right:${v.fleche === false ? 0 : 110}px">${txt(v.texte)}</p>
</div>
${v.fleche === false ? '' : fleche()}
</body>`;
  },

  // C · Mosaïque — « Retour en images »
  C(v, base) {
    const p = v.photos || [];
    const g = 22, m = 50, wi = W - 2 * m, hHaut = 430, hCarte = 300, hBas = H - 2 * m - hHaut - hCarte - 2 * g;
    const w2 = (wi - g) / 2, w3 = (wi - 2 * g) / 3;
    let h = '';
    for (let i = 0; i < 2; i++) h += photo(p[i], base, `position:absolute;left:${m + i * (w2 + g)}px;top:${m}px;width:${w2}px;height:${hHaut}px`);
    for (let i = 0; i < 3; i++) h += photo(p[2 + i], base, `position:absolute;left:${m + i * (w3 + g)}px;top:${m + hHaut + hCarte + 2 * g}px;width:${w3}px;height:${hBas}px`);
    const lg = fs.existsSync(LOGO)
      ? `<img src="${url(LOGO)}" style="width:200px;height:200px;object-fit:contain;flex:none">`
      : (warn('LOGO MANQUANT : déposer logo/logo-fondation-galzin.png dans le skill — emplacement en pointillés à la place (ne pas publier).'),
        `<div class="logo" style="position:static;width:200px;height:200px;flex:none">LOGO<br>(à déposer)</div>`);
    return `<body style="background:${C.vertTendre}">
${h}
<div style="position:absolute;left:${m}px;top:${m + hHaut + g}px;width:${wi}px;height:${hCarte}px;background:${C.blanc};border-radius:${R}px;display:flex;align-items:center;gap:34px;padding:0 44px">
  ${lg}
  <div style="min-width:0;flex:1">
    <p class="accroche" style="font-size:40px;color:${C.vertFonce}">${txt(v.accroche || 'Retour en images')}</p>
    <h1 class="titre" data-fit="2" style="font-size:76px;margin-top:6px">${txt(v.titre)}</h1>
    <p class="courant" data-fit="2" style="font-size:28px;margin-top:10px">${txt(v.texte)}</p>
  </div>
</div>
${v.credit ? `<span class="credit" style="right:${m + 14}px;bottom:${m + 10}px">${esc(v.credit)}</span>` : ''}
</body>`;
  },

  // D · Chiffre clé — montant / impact
  D(v, base) {
    return `<body style="background:${C.brun};color:${C.creme}">
${logo()}
<p class="accroche" style="position:absolute;right:${M}px;top:${M}px;height:195px;width:560px;display:flex;align-items:center;justify-content:flex-end;text-align:right;font-size:44px;color:${C.or}">${txt(v.accroche || 'Notre soutien en un chiffre')}</p>
<div style="position:absolute;left:${M}px;right:${M}px;top:${M + 195 + 40}px">
  <div class="titre" data-fit="1" style="font-size:330px;color:${C.or};line-height:1;white-space:nowrap">${txt(v.chiffre)}</div>
  <h1 class="titre" data-fit="2" style="font-size:72px;margin-top:10px">${txt(v.titre)}</h1>
</div>
<div style="position:absolute;left:${M}px;right:${M}px;bottom:${M}px;height:300px;display:flex;align-items:center;gap:40px">
  ${photo(v.photo, base, 'width:300px;height:300px;flex:none', v.credit, v.cadrage)}
  <p class="accroche" data-fit="5" style="font-size:40px;flex:1">${txt(v.citation)}</p>
</div>
</body>`;
  },

  // E · Vœux — fêtes de fin d'année, nouvelle année (sans photo, ciel étoilé)
  E(v) {
    const etoile = (x, y, r, fill, o = 1) => {
      const k = r * 0.22;
      return `<path transform="translate(${x} ${y})" fill="${fill}" opacity="${o}" d="M0 ${-r}Q${k} ${-k} ${r} 0Q${k} ${k} 0 ${r}Q${-k} ${k} ${-r} 0Q${-k} ${-k} 0 ${-r}Z"/>`;
    };
    const ciel = [
      [540, 190, 150, C.or], [170, 90, 34, C.creme, .9], [860, 70, 44, C.creme, .9], [330, 300, 26, C.creme, .6],
      [770, 300, 30, C.creme, .7], [60, 250, 18, C.creme, .5], [960, 220, 20, C.creme, .5], [300, 110, 14, C.creme, .45],
      [700, 120, 16, C.creme, .5],
    ].map((e) => etoile(...e)).join('');
    const points = [[240, 215, 8], [820, 180, 9], [450, 60, 6], [640, 345, 7], [45, 110, 6], [985, 100, 6]]
      .map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${C.vert}"/>`).join('');
    return `<body style="background:${C.brun};color:${C.creme}">
${logo()}
<p class="accroche" style="position:absolute;right:${M}px;top:${M}px;height:195px;width:600px;display:flex;align-items:center;justify-content:flex-end;text-align:right;font-size:46px;color:${C.or}">${txt(v.accroche)}</p>
<svg style="position:absolute;left:${M - 30}px;top:${M + 195 + 20}px" width="${W - 2 * M + 60}" height="390" viewBox="0 0 1030 390">${ciel}${points}</svg>
<div style="position:absolute;left:${M}px;right:${M}px;bottom:${M + 74}px">
  <h1 class="titre" data-fit="3" style="font-size:124px;line-height:1.1">${txt(v.titre)}</h1>
  <p class="courant" data-fit="3" style="margin-top:26px;max-width:860px">${txt(v.texte)}</p>
</div>
<div class="label" style="position:absolute;left:${M}px;right:${M}px;bottom:${M - 34}px;height:58px;border-top:2px solid ${C.creme};display:flex;align-items:flex-end;justify-content:space-between;font-size:24px">
  <span>Fondation Galzin</span>
  <span><span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:${C.vert};margin-right:10px"></span>Sous l'égide de la Fondation de France</span>
</div>
</body>`;
  },
};

// Réduit le corps d'un texte tant qu'il dépasse son nombre de lignes max (data-fit) ou la largeur.
const FIT = `
for (const el of document.querySelectorAll('[data-fit]')) {
  const max = +el.dataset.fit; let fs = parseFloat(getComputedStyle(el).fontSize); const min = fs * 0.55;
  const trop = () => { const lh = parseFloat(getComputedStyle(el).lineHeight); const nowrap = getComputedStyle(el).whiteSpace === 'nowrap'; return el.getBoundingClientRect().height > lh * max + 2 || (nowrap && el.scrollWidth > el.clientWidth + 1); };
  while (trop() && fs > min) { fs -= 2; el.style.fontSize = fs + 'px'; }
  if (trop()) document.body.dataset.deborde = (document.body.dataset.deborde || '') + ' ' + el.textContent.slice(0, 30);
}`;

function controle(v, i) {
  const tout = JSON.stringify(v).toLowerCase();
  if (/artisan/.test(tout)) warn(`Visuel ${i + 1} : le mot « artisanal » est interdit (règle de marque Galzin).`);
  if (/#000\b|#000000|\bblack\b/.test(tout)) warn(`Visuel ${i + 1} : jamais de noir pur, utiliser le brun ${C.brun}.`);
  const blocs = ['titre', 'accroche', 'texte', 'citation'].filter((k) => v[k]).length;
  if (blocs > 3) warn(`Visuel ${i + 1} : plus de 3 blocs de texte.`);
}

(async () => {
  const args = process.argv.slice(2);
  const flags = args.filter((a) => a.startsWith('--'));
  const [specPath, outArg] = args.filter((a) => !a.startsWith('--'));
  if (!specPath) { console.error('usage : node fondation_kit.js carrousel.json [dossier_sortie] [--x2] [--html]'); process.exit(1); }
  const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
  const base = path.dirname(path.resolve(specPath));
  const out = path.resolve(outArg || base);
  fs.mkdirSync(out, { recursive: true });
  const slug = (spec.projet || 'projet').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const ver = 'v' + String(spec.version || 1).padStart(2, '0');
  const noms = { A: 'editorial', B: 'plein-cadre', C: 'mosaique', D: 'chiffre-cle', E: 'voeux' };

  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: flags.includes('--x2') ? 2 : 1 });
  const vus = {};
  for (const [i, v] of (spec.visuels || []).entries()) {
    const g = String(v.gabarit || '').toUpperCase();
    if (!G[g]) { warn(`Visuel ${i + 1} : gabarit « ${v.gabarit} » inconnu (A, B, C, D ou E).`); continue; }
    controle(v, i);
    vus[g] = (vus[g] || 0) + 1;
    const nom = `fondation_${slug}_${g}-${noms[g]}${vus[g] > 1 ? '-' + vus[g] : ''}_${ver}`;
    const html = `<!doctype html><html lang="fr"><meta charset="utf-8"><style>${css()}</style>${G[g](v, base)}</html>`;
    const tmp = path.join(out, nom + '.html');
    fs.writeFileSync(tmp, html);
    await page.goto(url(tmp));
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(FIT);
    const deb = await page.evaluate(() => document.body.dataset.deborde);
    if (deb) warn(`Visuel ${i + 1} (${g}) : texte trop long, à raccourcir →${deb}`);
    await page.screenshot({ path: path.join(out, nom + '.png') });
    if (!flags.includes('--html')) fs.unlinkSync(tmp);
    console.log('✓ ' + path.join(out, nom + '.png'));
  }
  const polices = await page.evaluate(() => ({ impact: document.fonts.check('40px Impact'), eroika: ['Eroika Slab', 'Eroika'].some((f) => document.fonts.check(`italic 40px "${f}"`)) }));
  await browser.close();
  if (!polices.impact) warn('Police Impact absente → repli Anton (à signaler à la livraison).');
  if (!polices.eroika) warn('Police Eroika absente → repli Fraunces Italic (à signaler à la livraison).');
  if (warnings.length) { console.log('\nÀ SIGNALER :'); warnings.forEach((w) => console.log(' ⚠ ' + w)); }
})();
