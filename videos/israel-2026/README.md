# Israël 2026 : reportage de 90 secondes

1920×1080, 25 i/s, 2 250 images, H.264 / AAC stéréo 48 kHz.

## Refaire le film

Il faut Python 3 et FFmpeg (avec libass et libx264). Rien d'autre à installer.

1. Rushes : le projet livré en zip contient déjà les extraits utiles dans `medias/`.
   Depuis Git, les récupérer (1,4 Go) avec `python3 telecharger.py`.
2. Musique : placer le fichier dans `audio/bande-son-originale.mp3` (absent de Git, droits non établis).
3. Lancer `python3 monter.py`. Après toute modification, `python3 monter.py --force` refait tout.

## Modifier

Tout est dans `montage.json` :
- `plans` : fichier, point d'entrée (`in`), début et fin dans le film (`de`, `a`), recadrage, mention à l'écran ;
- `titres` : début, fin, rubrique, précision ;
- `voix` : morceaux de la prise (début, fin) et position dans le film ;
- `sous_titres` : temps mesurés dans la prise de voix, recalés automatiquement.

Pour remplacer une illustration par une image officielle : déposer le fichier dans `medias/`,
changer `src` et `tag` du plan, puis relancer avec `--force`.
Pour changer la musique : remplacer le mp3 et ajuster `atrim` et `atempo` dans `audio()` de `monter.py`
(réglés pour l'enregistrement actuel de 96,9 s).

## Fichiers produits

| Fichier | Contenu |
|---|---|
| `renders/reportage.mp4` | Film final, voix + musique, sous-titres incrustés |
| `renders/reportage-sans-sous-titres.mp4` | Idem sans sous-titres (à utiliser avec le SRT) |
| `renders/reportage-hatikva-sans-voix.mp4` | Musique seule, sans sous-titres |
| `renders/reportage-voix-seule.mp4` | Voix seule, sous-titres incrustés, sans la musique |
| `sous-titres.srt` | Sous-titres français |
| `audio/voix.wav`, `musique.wav`, `mix.wav` | Pistes séparées calées sur 90 s |

Vérification des 20 innovations : `docs/VERIFICATION.md`. Origine et licence des images : `docs/MEDIAS.md`.
