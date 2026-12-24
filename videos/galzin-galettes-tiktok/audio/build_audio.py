#!/usr/bin/env python3
"""Bande-son du TikTok « galettes » (23 s, 48 kHz stéréo).

Produit dans ce dossier : heyyy.wav, voix.wav, musique.wav, sfx.wav, mix.wav, mix-sans-voix.wav.
Relancer :  python3 audio/build_audio.py   (depuis le dossier du projet ; nécessite ffmpeg et numpy)
"""
import os
import subprocess
import wave

import numpy as np

SR = 48000
DUREE = 23.0
N = int(SR * DUREE)
ICI = os.path.dirname(os.path.abspath(__file__))
PRISE_VOIX = os.path.join(ICI, "elevenlabs", "voix-chloe-A.mp3")
# v2 : voix d'homme adulte (ElevenLabs « Julien ») montée de 6 demi-tons, comme la vraie recette des Minions
PRISE_PARTS = os.path.join(ICI, "elevenlabs", "voix-chloe-parts-A.mp3")  # formats 4-6 / 8 / 10-12
PRISE_HEYYY = os.path.join(ICI, "heyyy-minion-v2-A.wav")
MUSIQUE = os.path.join(ICI, "..", "..", "galzin-commande", "audio", "musique.wav")

# (début de la coupe dans la prise, fin, instant où la phrase démarre dans la vidéo, retard de la parole dans la coupe)
PHRASES = [
    (0.00, 2.46, 1.85, 0.000),  # La galette des rois est de retour chez Galzin !
    (2.50, 6.90, 4.50, 0.127),  # Un feuilletage doré, bien croustillant, et une frangipane généreuse.
    (12.27, 15.93, 14.05, 0.150),  # Et dans chaque galette se cache une fève Les Minions : dix à collectionner !
    (15.97, 19.72, 17.75, 0.134),  # Rendez-vous dès le premier janvier en boutique, ou sur galzin.fr.
]
# Phrase des formats, reprise à part : (début, fin, instant du début de la parole, retard de la parole)
PHRASES_PARTS = [
    (4.50, 7.45, 8.85, 0.100),  # Quatre à six, huit, ou dix à douze parts,
    (8.58, 10.60, 11.85, 0.090),  # à partir de dix-sept euros quatre-vingt-dix.
]
HEYYY_A = 0.20


def lire(chemin):
    """Décode n'importe quel fichier audio en mono float32 à 48 kHz."""
    brut = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", chemin, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        check=True, capture_output=True,
    ).stdout
    return np.frombuffer(brut, dtype=np.float32).astype(np.float64)


def lire_stereo(chemin):
    brut = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", chemin, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
        check=True, capture_output=True,
    ).stdout
    return np.frombuffer(brut, dtype=np.float32).astype(np.float64).reshape(-1, 2)


def ecrire(nom, signal):
    s = np.clip(signal, -1.0, 1.0)
    if s.ndim == 1:
        s = np.stack([s, s], axis=1)
    with wave.open(os.path.join(ICI, nom), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((s * 32767.0).astype("<i2").tobytes())


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x * x)) + 1e-12)


def fondus(x, ms=12):
    n = int(SR * ms / 1000)
    y = x.copy()
    r = np.linspace(0, 1, n)
    y[:n] *= r
    y[-n:] *= r[::-1]
    return y


def poser(piste, clip, t):
    i = int(round(t * SR))
    j = min(len(piste), i + len(clip))
    if j > i:
        piste[i:j] += clip[: j - i]


# ── Voix off : phrases nivelées une par une puis posées sur leur scène
voix = np.zeros(N)
CIBLE_VOIX = -16.6
for prise, a, b, t, retard in [(lire(PRISE_VOIX), *p) for p in PHRASES] + [(lire(PRISE_PARTS), *p) for p in PHRASES_PARTS]:
    seg = fondus(prise[int(a * SR): int(b * SR)])
    actif = seg[np.abs(seg) > 0.01]
    seg = seg * 10 ** ((CIBLE_VOIX - rms_db(actif)) / 20)
    poser(voix, seg, t - retard)
voix = np.tanh(voix * 1.2) / np.tanh(1.2) * 0.9  # léger limiteur

# ── Le « HEYYY ! » du Minion
h = fondus(lire(PRISE_HEYYY), 6)
h = h * 10 ** ((-16.0 - rms_db(h[np.abs(h) > 0.01])) / 20)
heyyy = np.zeros(N)
poser(heyyy, np.tanh(h * 1.1) / 1.1 * 0.97, HEYYY_A)

# ── Musique : même fond que les autres TikTok, baissée en douceur sous la voix
mus = lire_stereo(MUSIQUE)[:N]
if len(mus) < N:
    mus = np.vstack([mus, np.zeros((N - len(mus), 2))])
t = np.arange(N) / SR
gain_db = np.interp(t, [0.0, 0.05, 1.55, 1.95, 21.1, 21.9, DUREE], [-3.0, -3.0, -3.0, -8.5, -8.5, -1.5, -1.5])
musique = mus * (10 ** (gain_db / 20))[:, None]

# ── Effets synthétisés
rng = np.random.default_rng(1938)


def env(n, attaque, chute):
    x = np.arange(n) / SR
    return np.minimum(x / attaque, 1.0) * np.exp(-np.maximum(x - attaque, 0) / chute)


def souffle(duree=0.45, f0=500.0, f1=3200.0, niveau=0.16):
    n = int(SR * duree)
    bruit = rng.standard_normal(n)
    spectre = np.fft.rfft(bruit)
    f = np.fft.rfftfreq(n, 1 / SR)
    sortie = np.zeros(n)
    for k, fc in enumerate(np.linspace(f0, f1, 6)):
        bande = np.fft.irfft(spectre * np.exp(-0.5 * ((f - fc) / (fc * 0.35)) ** 2), n)
        centre = (k + 0.5) / 6
        x = np.arange(n) / n
        sortie += bande * np.exp(-0.5 * ((x - centre) / 0.16) ** 2)
    sortie *= np.hanning(n)
    return sortie / np.max(np.abs(sortie)) * niveau


def pop(f0=620.0, f1=230.0, duree=0.09, niveau=0.3):
    n = int(SR * duree)
    f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.03) * niveau


def boing(duree=0.42, niveau=0.26):
    n = int(SR * duree)
    x = np.arange(n) / SR
    f = 260 + 520 * (1 - np.exp(-x / 0.09)) + 40 * np.sin(2 * np.pi * 14 * x)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.16) * niveau


def ding(f=1318.5, duree=0.9, niveau=0.2):
    n = int(SR * duree)
    x = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * x) + 0.45 * np.sin(2 * np.pi * f * 2.0 * x) + 0.2 * np.sin(2 * np.pi * f * 3.01 * x)
    return s * env(n, 0.003, 0.22) * niveau / 1.65


def carillon(notes=(1046.5, 1318.5, 1568.0, 2093.0), pas=0.085, niveau=0.17):
    n = int(SR * (pas * len(notes) + 1.0))
    s = np.zeros(n)
    for k, f in enumerate(notes):
        d = ding(f, 0.95, niveau)
        i = int(k * pas * SR)
        s[i: i + len(d)] += d[: n - i]
    return s


sfx = np.zeros(N)
poser(sfx, boing(), 0.03)  # le Minion surgit
poser(sfx, pop(520, 260, 0.1, 0.22), 0.40)  # la bulle
for instant in (1.55, 4.12, 8.42, 13.72, 17.35):  # changements de scène
    poser(sfx, souffle(), instant)
poser(sfx, pop(), 2.75)  # « est de retour chez Galzin »
for instant in (8.85, 9.75, 10.35):  # les trois tailles
    poser(sfx, pop(480, 210, 0.1, 0.26), instant + 0.12)
poser(sfx, ding(1568.0), 12.50)  # le prix
for k in range(10):  # les dix fèves
    poser(sfx, pop(700 + 45 * k, 380, 0.06, 0.13), 15.2 + 0.08 * k + 0.1)
poser(sfx, carillon(), 16.45)  # « 10 à collectionner »
poser(sfx, pop(), 18.25)  # « Dès le 1er janvier »
poser(sfx, carillon((1318.5, 1568.0, 2093.0), 0.09, 0.14), 20.10)  # galzin.fr

sfx *= 1.25

# ── Mixages (limiteur doux, crête à −1 dB)
st = lambda x: np.stack([x, x], axis=1)
limiter = lambda x: np.tanh(x * 1.3) * 0.9
sans_voix = limiter(musique + st(sfx) + st(heyyy))
complet = limiter(musique + st(sfx) + st(heyyy) + st(voix))

ecrire("voix.wav", voix)
ecrire("heyyy.wav", heyyy)
ecrire("musique.wav", musique)
ecrire("sfx.wav", sfx)
ecrire("mix.wav", complet)
ecrire("mix-sans-voix.wav", sans_voix)
for nom, s in (("voix", voix), ("heyyy", heyyy), ("musique", musique), ("sfx", sfx), ("mix", complet)):
    print(f"{nom:8s} pic {20 * np.log10(np.max(np.abs(s)) + 1e-12):6.1f} dB   rms {rms_db(s):6.1f} dB")
