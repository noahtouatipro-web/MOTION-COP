// Génère index.html (montage complet) et un fichier HTML par élément dans elements/.
// Usage : node build-elements.mjs   (puis ./render-all.sh)
import { writeFileSync, mkdirSync } from "node:fs";

const css = (base) => `
      @font-face { font-family: "Anton"; src: url(${base}assets/fonts/anton-latin-400-normal.woff2); }
      @font-face { font-family: "Zilla Slab"; font-weight: 700; font-style: normal; src: url(${base}assets/fonts/zilla-slab-latin-700-normal.woff2); }
      @font-face { font-family: "Zilla Slab"; font-weight: 700; font-style: italic; src: url(${base}assets/fonts/zilla-slab-latin-700-italic.woff2); }
      :root { --choc: #5C2E15; --fonce: #3B1F0E; --creme: #FDF0E2; --sable: #EEDDC5; --caramel: #C58243; --cu3: #F1C680; --orange: #E8721D; --rouge: #E30F20; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: __BG__; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; background: __BG__; }
      .el { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
      .abs { position: absolute; display: block; }
      .ch { display: inline-block; }
      .st, .seal { display: block; }
      .logo { border-radius: 50%; box-shadow: 0 0 0 7px var(--creme); }

      /* bandeau titre */
      .t1 { font-family: "Anton", sans-serif; font-size: 128px; line-height: 1; color: var(--creme); white-space: nowrap; letter-spacing: 1px; }
      .t2 { display: flex; align-items: center; gap: 16px; white-space: nowrap; }
      .t2s { font-family: "Zilla Slab", serif; font-weight: 700; font-style: italic; font-size: 104px; line-height: 1.1; color: var(--cu3); }

      /* badge 3+1 */
      .btxt { display: flex; flex-direction: column; align-items: center; justify-content: center; }
      .b1 { font-family: "Anton", sans-serif; line-height: 0.95; color: var(--creme); text-shadow: 0 0.045em 0 var(--fonce); letter-spacing: 0.01em; white-space: nowrap; }
      .b2 { font-family: "Anton", sans-serif; line-height: 1; color: var(--creme); text-shadow: 0 0.07em 0 var(--fonce); letter-spacing: 0.06em; white-space: nowrap; margin-top: 0.12em; }
      .rtxt { display: flex; align-items: center; justify-content: center; font-family: "Anton", sans-serif; font-size: 50px; color: var(--creme); letter-spacing: 2px; white-space: nowrap; }

      /* accroche */
      .row { display: flex; align-items: center; justify-content: center; }
      .pill { display: block; padding: 22px 52px 28px; background: var(--creme); border: 7px solid var(--fonce); border-radius: 80px; box-shadow: 0 12px 0 var(--fonce); }
      .pt { display: block; font-family: "Zilla Slab", serif; font-weight: 700; font-style: italic; font-size: 80px; line-height: 1.1; color: var(--choc); white-space: nowrap; }

      /* compteur */
      .past { display: flex; align-items: center; justify-content: center; border-radius: 50%; background: var(--choc); border: 7px solid var(--fonce); box-shadow: inset 0 0 0 6px var(--choc), inset 0 0 0 10px var(--cu3); }
      .past span { font-family: "Anton", sans-serif; font-size: 96px; line-height: 1; color: var(--creme); }

      /* final bas */
      .l1 { display: flex; align-items: baseline; gap: 20px; white-space: nowrap; font-size: 80px; }
      .l1a { font-family: "Anton", sans-serif; font-size: 1em; line-height: 1.1; color: var(--creme); letter-spacing: 1px; }
      .l1b { font-family: "Zilla Slab", serif; font-weight: 700; font-style: italic; font-size: 1.02em; line-height: 1.1; color: var(--cu3); }
      .promo { display: inline-block; padding: 6px 44px 12px; border-radius: 70px; border: 6px solid var(--creme); background: linear-gradient(100deg, var(--orange), var(--rouge)); transform-origin: 30% 50%; }
      .promo span { font-family: "Anton", sans-serif; font-size: 78px; line-height: 1.12; color: var(--creme); letter-spacing: 2px; white-space: nowrap; }

      /* étiquette cadeau */
      .tag { display: flex; flex-direction: column; align-items: center; justify-content: center; padding-top: 34px; background: var(--creme); border: 7px solid var(--fonce); border-radius: 44px; box-shadow: 0 12px 0 var(--fonce); }
      .hole { position: absolute; left: 50%; top: 18px; width: 34px; height: 34px; margin-left: -17px; border-radius: 50%; background: var(--fonce); }
      .tg1 { font-family: "Anton", sans-serif; font-size: 104px; line-height: 1.05; color: var(--choc); letter-spacing: 3px; white-space: nowrap; }
      .tg2 { font-family: "Zilla Slab", serif; font-weight: 700; font-style: italic; font-size: 88px; line-height: 1.05; color: var(--rouge); white-space: nowrap; }

      /* miam */
      .mtxt { display: flex; align-items: center; justify-content: center; }
      .mtxt span { font-family: "Zilla Slab", serif; font-weight: 700; font-style: italic; font-size: 92px; color: var(--creme); text-shadow: 0 6px 0 var(--fonce); white-space: nowrap; }

      /* end card */
      .col { display: flex; flex-direction: column; align-items: center; }
      .e1 { margin-top: 44px; font-family: "Anton", sans-serif; font-size: 190px; line-height: 1.05; color: var(--creme); white-space: nowrap; letter-spacing: 2px; }
      .e2 { display: flex; align-items: center; gap: 26px; margin-top: 4px; }
      .e2s { font-family: "Zilla Slab", serif; font-weight: 700; font-style: italic; font-size: 160px; line-height: 1.05; color: var(--cu3); white-space: nowrap; }
      .e3 { display: flex; align-items: center; justify-content: center; }
      .e3 span { display: block; font-family: "Zilla Slab", serif; font-weight: 700; font-size: 84px; color: var(--choc); }
`;

const page = ({ title, dur, body, bg = "#00FF00", base = "" }) => `<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>${title}</title>
    <script>window.GZ_ASSETS = "${base}assets/";</script>
    <script src="${base}assets/vendor/gsap.min.js"></script>
    <script src="${base}assets/kit.js"></script>
    <style>${css(base).replaceAll("__BG__", bg)}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="${dur}" data-width="1080" data-height="1920"></div>
    <script>
      GZ.run(function (root, tl, E) {
${body
  .trim()
  .split("\n")
  .map((l) => "        " + l.trim())
  .join("\n")}
      });
    </script>
  </body>
</html>
`;

// Éléments séparés (fond vert) : [fichier, titre, durée, code]
export const elements = [
  ["01-titre-buchettes-de-noel", "Titre — Les bûchettes de Noël", 5.5, `E.titre(root, tl, 0, { dur: 5.5 });`],
  ["02-laquelle-est-pour-toi", "Accroche — Laquelle est pour toi ?", 3.5, `E.laquelle(root, tl, 0, { dur: 3.5 });`],
  ["03-compteur-3-plus-1", "Compteur 1 · 2 · 3 · +1 offert", 5, `E.compteur(root, tl, 0, { dur: 5 });`],
  ["04-badge-3-plus-1-offert", "Badge 3+1 OFFERT", 5, `E.badge(root, tl, 0, { dur: 5 });`],
  ["05-final-haut-3-plus-1", "Final (haut) — bûchettes de Noël + 3+1 offert", 5, `E.finalHaut(root, tl, 0, { dur: 5 });`],
  ["06-final-bas-3-plus-1", "Final (bas) — bûchettes de Noël + 3+1 offert", 5, `E.finalBas(root, tl, 0, { dur: 5 });`],
  ["07-neige-boucle", "Neige (boucle 10 s)", 10, `E.neige(root, tl, 0, { loop: 10 });`],
  ["08-etincelles-dorees", "Étincelles dorées", 3, `E.etincelles(root, tl, 0, { dur: 3 });`],
  ["09-transition-vague", "Transition vague chocolat", 1.4, `E.transition(root, tl, 0);`],
  ["10-etiquette-noel-chez-galzin", "Étiquette — C'est Noël chez Galzin", 4, `E.etiquette(root, tl, 0, { dur: 4 });`],
  ["11-sticker-miam", "Sticker — Miam !", 2.5, `E.miam(root, tl, 0, { dur: 2.5, cx: 540, cy: 960 });`],
  ["12-fleche", "Flèche dessinée", 2.5, `E.fleche(root, tl, 0, { dur: 2.5 });`],
];

mkdirSync("elements", { recursive: true });
for (const [file, title, dur, body] of elements) {
  writeFileSync(`elements/${file}.html`, page({ title: `Galzin bûchettes — ${title}`, dur, body, base: "../" }));
}

// End card plein écran (opaque)
writeFileSync(
  "elements/13-end-card.html",
  page({ title: "Galzin bûchettes — End card", dur: 4, bg: "#5C2E15", base: "../", body: `E.neige(root, tl, 0, { dur: 4, loop: 10, n: 26, seed: 77 });\nE.endCard(root, tl, 0, { dur: 4 });` }),
);

// Montage complet, calé sur la timeline CapCut de la vidéo (22 s ; le final tient jusqu'au bout)
// Coupes : 0 · 0,68 · 1,62 · 2,77 · 3,90 · 4,85 · 6,03 · 7,15 · 8,57 — cuillère ≈ 12,7 — part coupée ≈ 19,6
const montage = `
E.titre(root, tl, 0, { dur: 5.95 });
[0.68, 1.62, 2.77, 3.90, 4.85].forEach(function (t, i) { E.burst(root, tl, t, { seed: 30 + i, cy: 900, r0: 250, r1: 365, n: 8 }); });
E.burst(root, tl, 6.03, { seed: 40, cy: 900, r0: 250, r1: 365, n: 10 });
E.burst(root, tl, 7.15, { seed: 41, cy: 900, r0: 250, r1: 365, n: 10 });
E.etiquette(root, tl, 8.6, { dur: 3.9 });
E.miam(root, tl, 14.6, { dur: 2.3, cx: 215, cy: 790, R: 124 });
E.finalHaut(root, tl, 17.0, { dur: 5 });
`;
writeFileSync("index.html", page({ title: "Galzin — Bûchettes de Noël : habillage complet fond vert (22 s)", dur: 22, body: montage }));

console.log("OK :", elements.length + 1, "éléments + index.html");
