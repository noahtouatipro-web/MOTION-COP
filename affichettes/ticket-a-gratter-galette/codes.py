"""Codes de vérification des tickets à gratter Galzin.

Usage : python3 codes.py --total 5000 --gagnants 60 [--sortie codes]
  ->  codes-imprimeur.csv   un code par ticket + son résultat (GAGNÉ / PERDU), mélangés : à envoyer à l'imprimeur
  ->  codes-gagnants.csv    la liste des seuls codes gagnants, avec une colonne « utilisé le » : à garder pour soi

Chaque code est unique et tiré au hasard : impossible de deviner un code gagnant à partir d'un autre.
Les lettres et chiffres qui se confondent sur une photo (0/O, 1/I/L, 5/S, 2/Z, 8/B) ne sont pas utilisés.
"""
import argparse
import csv
import secrets
from pathlib import Path

ALPHABET = "ACDEFGHJKMNPQRTUVWXY34679"


def code():
    c = "".join(secrets.choice(ALPHABET) for _ in range(8))
    return f"GZ-{c[:4]}-{c[4:]}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--total", type=int, required=True, help="nombre total de tickets imprimés")
    ap.add_argument("--gagnants", type=int, required=True, help="nombre de tickets gagnants parmi eux")
    ap.add_argument("--sortie", default="codes", help="préfixe des fichiers produits")
    a = ap.parse_args()
    if not 0 <= a.gagnants <= a.total:
        ap.error("--gagnants doit être compris entre 0 et --total")
    codes = set()
    while len(codes) < a.total:
        codes.add(code())
    codes = list(codes)
    rng = secrets.SystemRandom()
    rng.shuffle(codes)
    gagnants = set(codes[:a.gagnants])
    rng.shuffle(codes)
    with Path(f"{a.sortie}-imprimeur.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["ticket", "code", "resultat"])
        for i, c in enumerate(codes, 1):
            w.writerow([i, c, "GAGNÉ !" if c in gagnants else "PERDU"])
    with Path(f"{a.sortie}-gagnants.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["code", "utilisé le", "e-mail du gagnant"])
        for c in sorted(gagnants):
            w.writerow([c, "", ""])
    print(f"{a.total} codes, dont {a.gagnants} gagnants -> {a.sortie}-imprimeur.csv, {a.sortie}-gagnants.csv")


if __name__ == "__main__":
    main()
