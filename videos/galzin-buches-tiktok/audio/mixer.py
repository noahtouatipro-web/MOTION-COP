"""Fabrique les pistes audio du TikTok bûches (48 kHz stéréo, 28 s).

  voix.wav            voix off ElevenLabs (prise A), calée à 0,25 s
  musique.wav         musique de Noël, baissée sous la voix
  sfx.wav             effets sonores calés à l'image
  mix.wav             voix + musique + effets
  mix-sans-voix.wav   musique (pleine) + effets

Usage : python3 mixer.py   (depuis le dossier audio/)
"""
import os
import subprocess
import wave

import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__))
SR = 48000
DUREE = 28.0
N = int(SR * DUREE)
DEPART_VOIX = 0.25      # la prise démarre 0,25 s après le début de la vidéo
FIN_VOIX = 26.45
COUPE_MUSIQUE = 0.45    # silence au début du morceau


def lire(chemin, canaux):
    brut = subprocess.run(["ffmpeg", "-v", "error", "-i", chemin, "-ac", str(canaux), "-ar", str(SR), "-f", "f32le", "-"],
                          capture_output=True, check=True).stdout
    return np.frombuffer(brut, dtype="<f4").reshape(-1, canaux).astype(np.float64)


def ecrire(nom, x):
    x = np.clip(x, -1, 1)
    with wave.open(os.path.join(ICI, nom), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def db(v):
    return 10 ** (v / 20)


def rms(x):
    return np.sqrt((x ** 2).mean() + 1e-12)


def poser(piste, son, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    son = son[: max(0, N - i)]
    g, d = gain * (1 - max(pan, 0)), gain * (1 + min(pan, 0))
    piste[i:i + len(son), 0] += son * g
    piste[i:i + len(son), 1] += son * d


# ── voix ────────────────────────────────────────────────────────────────────
v = lire(os.path.join(ICI, "elevenlabs", "voix-chloe-prise-A.mp3"), 1)[:, 0]
parle = np.abs(v) > 0.02
v *= db(-19) / rms(v[parle])                       # niveau moyen de la voix
voix = np.zeros((N, 2))
poser(voix, v, DEPART_VOIX)

# ── musique ─────────────────────────────────────────────────────────────────
m = lire(os.path.join(ICI, "elevenlabs", "musique-noel.mp3"), 2)[int(COUPE_MUSIQUE * SR):]
m = np.vstack([m, np.zeros((max(0, N - len(m)), 2))])[:N]
m *= db(-20) / rms(m[: int(26 * SR)])
t = np.arange(N) / SR
sortie = np.clip((DUREE - t) / 1.3, 0, 1) ** 1.5    # fondu de fin 26,7 → 28
entree = np.clip(t / 0.05, 0, 1)
# ducking doux et régulier : musique à −9 dB sous la voix, rampes de 0,4 s
sous = np.interp(t, [0, DEPART_VOIX - 0.1, DEPART_VOIX + 0.3, FIN_VOIX, FIN_VOIX + 0.6, DUREE], [1, 1, db(-9), db(-9), 1, 1])
musique = m * (sortie * entree * sous)[:, None] * db(-2)
musique_pleine = m * (sortie * entree)[:, None] * db(2)


# ── effets ──────────────────────────────────────────────────────────────────
def whoosh(d=0.5):
    n = int(d * SR)
    rng = np.random.default_rng(3)
    bruit = rng.standard_normal(n)
    f = np.geomspace(350, 3800, n)                  # le filtre monte
    a = 1 - np.exp(-2 * np.pi * f / SR)
    b = 1 - np.exp(-2 * np.pi * (f * 0.35) / SR)
    y = np.zeros(n); lp = lp2 = 0.0
    for i in range(n):
        lp += a[i] * (bruit[i] - lp); lp2 += b[i] * (bruit[i] - lp2)
        y[i] = lp - lp2
    env = np.sin(np.pi * np.arange(n) / n) ** 2
    return y * env / (np.abs(y).max() + 1e-9)


def pop(f0=560.0, d=0.11):
    n = int(d * SR); x = np.arange(n) / SR
    f = f0 * np.exp(-x * 9)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 34)
    y[: 48] *= np.linspace(0, 1, 48)
    return y


def cloche(f=1318.5, d=1.1):
    n = int(d * SR); x = np.arange(n) / SR
    y = sum(g * np.sin(2 * np.pi * f * k * x) * np.exp(-x * a) for k, g, a in [(1, 1, 4.5), (2.0, 0.35, 6), (2.76, 0.22, 8), (5.4, 0.08, 12)])
    y[: 96] *= np.linspace(0, 1, 96)
    return y / np.abs(y).max()


def scintille():
    y = np.zeros(int(0.9 * SR))
    for i, f in enumerate([2093, 2637, 3136, 4186, 5274]):
        c = cloche(f, 0.5) * (0.9 - i * 0.1)
        j = int(i * 0.055 * SR); y[j:j + len(c)] += c[: len(y) - j]
    return y / np.abs(y).max()


def boum(d=0.3):
    n = int(d * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(120 * np.exp(-x * 12)) / SR) * np.exp(-x * 14)


sfx = np.zeros((N, 2))
W = whoosh()
for tt in (1.82, 7.2, 17.62, 22.75):                # le bandeau monte / descend, changements de scène
    poser(sfx, W, tt, db(-17))
for i, tt in enumerate((3.08, 3.88, 4.6)):          # les trois traditions
    poser(sfx, pop(520 + i * 60), tt, db(-15), pan=(-0.3, 0.3, -0.3)[i])
for i, tt in enumerate((8.6, 9.5, 10.4, 11.5, 12.4, 13.5)):   # les six créations
    poser(sfx, pop(500 + i * 35), tt, db(-15))
poser(sfx, pop(760), 15.15, db(-16), pan=0.3)       # pastille « Glacée »
poser(sfx, cloche(1318.5), 5.45, db(-19))           # 24,50 €
poser(sfx, cloche(1318.5), 16.4, db(-19))           # 27,50 €
poser(sfx, boum(), 18.12, db(-10))                  # « NOUVEAU »
poser(sfx, pop(440, 0.14), 19.35, db(-14))          # la bûche pralinée arrive
poser(sfx, cloche(1568.0, 1.4), 21.3, db(-16))      # 12,90 €
poser(sfx, scintille(), 21.34, db(-20))
poser(sfx, pop(600), 22.95, db(-16))                # logo
poser(sfx, cloche(2093.0, 1.2), 23.72, db(-21))     # galzin.fr

# ── sorties ─────────────────────────────────────────────────────────────────
def limite(x, plafond=db(-1.0)):
    p = np.abs(x).max()
    return x * (plafond / p) if p > plafond else x


ecrire("voix.wav", limite(voix))
ecrire("musique.wav", limite(musique))
ecrire("sfx.wav", limite(sfx))
ecrire("mix.wav", limite((voix + musique + sfx) * db(4)))
ecrire("mix-sans-voix.wav", limite((musique_pleine + sfx * db(3)) * db(2)))
print("pistes écrites dans", ICI)
