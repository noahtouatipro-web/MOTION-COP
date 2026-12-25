#!/usr/bin/env python3
"""Télécharge dans medias/ les rushes utilisés par montage.json (1,4 Go), depuis leurs pages d'origine.
Usage : python3 telecharger.py            télécharge ce qui manque
        python3 telecharger.py --verifier  affiche seulement les adresses et tailles"""
import json, os, re, shutil, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NASA = {  # fichier : (identifiant images.nasa.gov, variante)
    'n_orga.mp4': ('KSC-20201202-MH-GEB01-0001-CRS_21_Broll_Brain_Organoids_Bacterial_Adhesion_and_Corrosion_Micro_14-3264276', '~large.mp4'),
    'n_earthset.mp4': ('ART-DL-1_2022_325_1209_SHARED_art001m1013251209', '~large.mp4'),
    'n_flare.mp4': ('GSFC_20160426_SDO_m12224_SolarFlare', '~large.mp4'),
    'n_super.mp4': ('ARC-20190821-AAV3214-ModularSupercomputer-BRollResource-NASAWeb', '~large.mp4'),
    'n_cancer.jpg': ('0004391', '~orig.jpg'), 'n_peacoq.jpg': ('PIA25260', '~orig.jpg'),
    'n_telaviv.jpg': ('iss074e0043774', '~orig.jpg'), 'n_vest1.jpg': ('iss061e147629', '~orig.jpg'),
    'n_vest2.jpg': ('iss061e145988', '~orig.jpg'), 'n_zohar3.jpg': ('KSC-20220808-PH-FMX01_0031', '~orig.jpg'),
    'n_zohar4.jpg': ('KSC-20230117-PH-KLS01_0037', '~orig.jpg')}
DVIDS = {
    'd_lab.mp4': ('video/775855/b-roll-tripler-army-medical-center-panther-fusion', r'https://[^"\' ]+\.mp4'),
    'd_tavr.jpg': ('image/4013753/wbamc-doctors-perform-first-tavr-el-paso', r'https://[^"\' ]+(?:2000|1000)w_q95\.jpg'),
    'd_h2.jpg': ('image/10073101/h2-stalker-familiarization-mcagcc', r'https://[^"\' ]+(?:2000|1000)w_q95\.jpg')}

def ouvre(u, methode='GET'):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}, method=methode), timeout=60)

def adresse(f):
    if f in NASA:
        ident, var = NASA[f]
        h = [i['href'] for i in json.load(ouvre('https://images-api.nasa.gov/asset/' + urllib.parse.quote(ident)))['collection']['items']]
        c = [x for x in h if x.endswith(var)] or [x for x in h if '~large' in x] or [x for x in h if x.endswith('~orig.mp4')]
        return c[0].replace('http://', 'https://').replace(' ', '%20')
    if f in DVIDS:
        page, motif = DVIDS[f]
        c = re.findall(motif, ouvre('https://www.dvidshub.net/' + page).read().decode('utf8', 'ignore'))
        return ([x for x in c if '2000w' in x] or c)[0]
    slug = f[4:-4]  # cov_<slug>.mp4
    t = ouvre('https://coverr.co/videos/' + slug).read().decode('utf8', 'ignore')
    return re.search(r'"contentUrl":"(https://cdn\.coverr\.co/videos/[^"]+\.mp4)"', t).group(1)

def traite(f):
    but = 'medias/' + f
    try:
        if '--verifier' in sys.argv:
            u = adresse(f); return f"{f}  {int(ouvre(u, 'HEAD').headers.get('Content-Length') or 0)/1e6:.1f} Mo  {u}"
        if os.path.exists(but): return f'{f}  déjà présent'
        with ouvre(adresse(f)) as r, open(but + '.part', 'wb') as o: shutil.copyfileobj(r, o)
        os.replace(but + '.part', but); return f'{f}  {os.path.getsize(but)/1e6:.1f} Mo'
    except Exception as e: return f'{f}  ÉCHEC : {e}'

if __name__ == '__main__':
    os.makedirs('medias', exist_ok=True)
    fichiers = sorted({p['src'] for p in json.load(open('montage.json', encoding='utf8'))['plans']})
    with ThreadPoolExecutor(4) as ex: r = list(ex.map(traite, fichiers))
    print('\n'.join(r)); sys.exit(any('ÉCHEC' in x for x in r))
