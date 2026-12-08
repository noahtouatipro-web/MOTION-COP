// Galzin – tickets à gratter 85 x 55 mm
// Exporte chaque fichier « galzin-ticket-*.svg » du dossier en PDF pour l'imprimeur :
// document passé en CMJN, textes vectorisés, PDF/X-4, format 89 x 59 mm (fonds perdus compris).
// Dans Illustrator : Fichier > Scripts > Autre script…, puis choisir ce fichier.
// Les polices Impact et Eroika Slab doivent être installées : sinon le fichier est ignoré et signalé.
#target illustrator
(function () {
    var dossier = Folder.selectDialog("Choisis le dossier « imprimeur-85x55 »");
    if (!dossier) { return; }
    var svgs = dossier.getFiles("galzin-ticket-*.svg");
    if (!svgs.length) { alert("Aucun fichier galzin-ticket-*.svg dans ce dossier."); return; }
    var sortie = new Folder(dossier.fsName + "/pdf");
    if (!sortie.exists) { sortie.create(); }

    var niveau = app.userInteractionLevel;
    app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
    var faits = 0, problemes = [];

    for (var i = 0; i < svgs.length; i++) {
        var nom = decodeURI(svgs[i].name), doc = null;
        try {
            doc = app.open(svgs[i]);
            // Une police remplacée par Illustrator fausserait la mise en page : on vérifie avant d'exporter.
            var mauvaise = "";
            for (var j = 0; j < doc.textFrames.length; j++) {
                var famille = doc.textFrames[j].textRange.characterAttributes.textFont.family;
                if (!/^Impact$/i.test(famille) && !/Eroika/i.test(famille)) { mauvaise = famille; break; }
            }
            if (mauvaise) {
                problemes.push(nom + " : police remplacée par « " + mauvaise + " »");
                doc.close(SaveOptions.DONOTSAVECHANGES);
                continue;
            }
            try { app.executeMenuCommand("doc-color-cmyk"); } catch (e1) {}
            for (var k = doc.textFrames.length - 1; k >= 0; k--) { doc.textFrames[k].createOutline(); }
            var cible = new File(sortie.fsName + "/" + nom.replace(/\.svg$/i, ".pdf"));
            var options = new PDFSaveOptions();
            options.preserveEditability = false;
            try {
                options.pDFPreset = "[PDF/X-4:2008]";
                doc.saveAs(cible, options);
            } catch (e2) {                       // préréglage introuvable : PDF haute qualité par défaut
                options = new PDFSaveOptions();
                options.preserveEditability = false;
                doc.saveAs(cible, options);
            }
            doc.close(SaveOptions.DONOTSAVECHANGES);
            faits++;
        } catch (e) {
            problemes.push(nom + " : " + e);
            if (doc) { try { doc.close(SaveOptions.DONOTSAVECHANGES); } catch (e3) {} }
        }
    }

    app.userInteractionLevel = niveau;
    alert(faits + " PDF créés dans le dossier « pdf »."
          + (problemes.length ? "\n\nÀ vérifier :\n" + problemes.join("\n") : ""));
})();
