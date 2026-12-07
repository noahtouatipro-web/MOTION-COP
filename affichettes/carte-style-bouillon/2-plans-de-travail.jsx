// Galzin - cree 2 plans de travail (La carte / Les boissons) a partir des rectangles du calque PLANS_DE_TRAVAIL.
// Dans Illustrator : ouvrir le SVG, puis Fichier > Scripts > Autre script... et choisir ce fichier.
(function () {
    if (app.documents.length === 0) { alert("Ouvre d'abord le SVG de la carte."); return; }
    var doc = app.activeDocument, noms = ["plan-recto", "plan-verso"], titres = ["La carte", "Les boissons"], faits = 0;
    for (var i = 0; i < noms.length; i++) {
        try {
            var r = doc.pageItems.getByName(noms[i]);
            r.locked = false; r.hidden = false;
            var ab = doc.artboards.add(r.geometricBounds);
            ab.name = titres[i];
            r.remove();
            faits++;
        } catch (e) {}
    }
    if (faits === 2) { doc.artboards.remove(0); alert("2 plans de travail crees : La carte et Les boissons."); }
    else { alert("Rectangles plan-recto / plan-verso introuvables (" + faits + " trouve). Selectionne-les a la main puis Objet > Plans de travail > Convertir en plans de travail."); }
})();
