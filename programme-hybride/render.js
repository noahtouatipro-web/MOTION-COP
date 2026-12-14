// Rendu PDF A4 : node render.js  (+ --png pour des aperçus page par page dans le dossier donné)
const path = require("path");
const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.goto("file://" + path.join(__dirname, "index.html"));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(__dirname, "athlete-performance-system-hybrid-training-program.pdf"),
    width: "210mm",
    height: "297mm",
    printBackground: true,
    preferCSSPageSize: true,
  });
  const i = process.argv.indexOf("--png");
  if (i > -1) {
    const out = process.argv[i + 1];
    const pages = await page.$$(".page");
    for (let n = 0; n < pages.length; n++) {
      await pages[n].screenshot({ path: path.join(out, `page-${n + 1}.png`) });
    }
  }
  await browser.close();
})();
