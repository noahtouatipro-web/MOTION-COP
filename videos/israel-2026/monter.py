#!/usr/bin/env python3
"""Monte « Israël 2026 » à partir de montage.json (FFmpeg seul).
Usage : python3 monter.py [--force]     Sorties dans renders/ et audio/."""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
M = json.load(open('montage.json', encoding='utf8'))
W, H, FPS, DUR = 1920, 1080, 25, 90
FORCE = '--force' in sys.argv
os.makedirs('tmp', exist_ok=True); os.makedirs('renders', exist_ok=True)

def ff(*a, grab=False):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-y', *map(str, a)], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-3000:])
    return r.stderr

ENC = ['-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', FPS,
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']

def plan(p):
    n = round((p['a'] - p['de']) * FPS); out = f"tmp/{p['id']}.mp4"
    if os.path.exists(out) and not FORCE: return out
    lum = f",eq=brightness={p.get('lum', 0)}:contrast=1.03:saturation=1.02"
    if p.get('assombrir'): lum += f",colorlevels=romax={1-p['assombrir']}:gomax={1-p['assombrir']}:bomax={1-p['assombrir']*.7}"
    src = 'medias/' + p['src']
    if src.endswith('.jpg'):   # photo : léger mouvement avant, sans saccade
        x, y, w = p['cadre']; h = round(w * 9 / 16)
        vf = (f"crop='min({w},iw-{x})':'min({h},ih-{y})':{x}:{y},scale=5760:3240:force_original_aspect_ratio=increase,crop=5760:3240,"
              f"zoompan=z='1+0.05*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s={W}x{H}:fps={FPS}{lum},setsar=1,format=yuv420p")
        ff('-i', src, '-vf', vf, '-frames:v', n, *ENC, out)
    else:
        z = p.get('zoom', 1); 
        vf = (f"fps={FPS},scale={round(W*z/2)*2}:{round(H*z/2)*2}:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop={W}:{H}{lum},setsar=1,format=yuv420p")
        ff('-ss', p['in'], '-i', src, '-vf', vf, '-frames:v', n, *ENC, out)
    return out

def ts(t, srt=False):
    c = round(t * (1000 if srt else 100)); u = 1000 if srt else 100
    s, r = divmod(c, u); h, s = divmod(s, 3600); m, s = divmod(s, 60)
    return f'{h:02d}:{m:02d}:{s:02d},{r:03d}' if srt else f'{h}:{m:02d}:{s:02d}.{r:02d}'

def cale(t):  # temps dans la prise de voix -> temps du film
    for a, b, s in M['voix']:
        if a - .15 <= t <= b + .15: return t - a + s
    raise ValueError(t)

def cues():  # sous-titres calés, sans chevauchement
    c = [[cale(a), cale(b) + .12, t] for a, b, t in M['sous_titres']]
    for x, y in zip(c, c[1:]): x[1] = min(x[1], y[0] - .04)
    return c

def ass(nom, avec_st):
    st = lambda n, f, sz, al, ml, mv, col='&H00FFFFFF', bs=1, ol=0, sh=0, back='&H00000000': \
        f'Style: {n},{f},{sz},{col},{col},{back},{back},0,0,0,0,100,100,0,0,{bs},{ol},{sh},{al},{ml},{ml},{mv},1'
    L = ['[Script Info]', 'ScriptType: v4.00+', f'PlayResX: {W}', f'PlayResY: {H}', 'WrapStyle: 2', 'ScaledBorderAndShadow: yes', 'YCbCr Matrix: TV.709', '',
         '[V4+ Styles]', 'Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
         st('Titre', 'Inter IS Bold', 62, 7, 126, 62, ol=2, sh=1, back='&H40351D10'), st('Sous', 'Inter IS Medium', 35, 7, 126, 134, '&H00F6E3D2', ol=2, sh=1, back='&H40351D10'),
         st('Barre', 'Inter IS Bold', 20, 7, 0, 0, '&H00EAB977'), st('Tag', 'Inter IS Medium', 24, 9, 98, 62, '&H00FFFFFF', ol=2, sh=1, back='&H40351D10'),
         st('ST', 'Inter IS Medium', 46, 2, 96, 66, bs=3, ol=12, back='&H4A351D10'), st('Grand', 'Inter IS Bold', 104, 5, 96, 0), st('Moyen', 'Inter IS Medium', 48, 5, 96, 0, '&H00EAB977'),
         st('Credit', 'Inter IS Medium', 24, 2, 96, 62, '&H00D8C8BC'),
         '', '[Events]', 'Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
    ev = lambda a, b, s, t, l=1: L.append(f'Dialogue: {l},{ts(a)},{ts(b)},{s},,0,0,0,,{t}')
    co2 = lambda t, z: t.replace('CO₂', 'CO{\\fs%d}2{\\fs%d}' % (round(z * .68), z)).replace('\n', '\\N')
    for a, b, t, s in M['titres']:
        ev(a, b, 'Barre', r'{\fad(200,200)\p1\pos(96,66)}m 0 0 l 8 0 8 108 0 108')
        ev(a, b, 'Titre', r'{\fad(200,200)}' + t); ev(a, b, 'Sous', r'{\fad(200,200)}' + co2(s, 35))
    for p in M['plans']:
        if p.get('tag'): ev(p['de'], p['a'], 'Tag', p['tag'])
    ev(6.2, 9.95, 'Grand', r'{\fad(300,200)\pos(960,480)}Israël 2026')
    ev(6.5, 9.95, 'Moyen', r'{\fad(300,200)\pos(960,590)}Les innovations qui façonnent demain')
    ev(86.1, 90, 'Grand', r'{\fad(300,0)\pos(960,450)}Israël 2026'); ev(86.3, 90, 'Moyen', r'{\fad(300,0)\pos(960,560)}Sciences et innovations')
    ev(86.3, 90, 'Credit', r'{\fad(300,0)}Images : NASA · JAXA/K. Yui · DVIDS (M. Sanchez, G. Hanson, J. Billon, M. Walsh) · Coverr\NVoix de synthèse : ElevenLabs · Source : ynet Global, « Israeli Breakthroughs 2026 »\NL’usage de visuels du département de la Défense des États-Unis n’implique ni ne constitue son approbation.')
    if avec_st:
        for a, b, t in cues(): ev(a, b, 'ST', co2(t, 46), 2)
    open(nom, 'w', encoding='utf8').write('\n'.join(L) + '\n')

def audio():
    if os.path.exists('audio/mix.wav') and not FORCE: return
    segs = [(s, s + b - a) for a, b, s in M['voix']]
    f = [f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b-a-.06:.3f}:d=0.06,aresample=48000,adelay={round(s*1000)}:all=1[v{i}]" for i, (a, b, s) in enumerate(M['voix'])]
    f = [x.replace('[0:a]', f'[p{i}]') for i, x in enumerate(f)]
    n = len(segs); f.insert(0, f'[0:a]aformat=channel_layouts=mono,highpass=f=70,asplit={n}' + ''.join(f'[p{i}]' for i in range(n)))
    f.append(''.join(f'[v{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0,apad=whole_dur={DUR},atrim=0:{DUR},acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000,pan=stereo|c0=c0|c1=c0')
    ff('-i', 'audio/voix-prise-elevenlabs.mp3', '-filter_complex', ';'.join(f), '-t', DUR, '-ar', 48000, '-c:a', 'pcm_s16le', 'audio/voix.wav')
    # Bande son : 94 s utiles resserrées à 89,7 s (+4,8 %, hauteur inchangée)
    ff('-i', 'audio/bande-son-originale.mp3', '-af', f'atrim=0.90:94.95,asetpts=PTS-STARTPTS,atempo={94.05/89.7:.5f},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.25,afade=t=out:st=88.4:d=1.5,apad=whole_dur={DUR}',
       '-t', DUR, '-ar', 48000, '-ac', 2, '-c:a', 'pcm_s16le', 'audio/musique.wav')
    env = '0'
    for s, e in segs: env = f'max({env},min(clip((t-{s-.45:.2f})/.45,0,1),clip(({e+.6:.2f}-t)/.6,0,1)))'
    ff('-i', 'audio/voix.wav', '-i', 'audio/musique.wav', '-filter_complex',
       f"[1:a]volume='0.55*pow(0.21,{env})':eval=frame[m];[0:a][m]amix=inputs=2:normalize=0[x]", '-map', '[x]', '-t', DUR, '-c:a', 'pcm_s24le', 'tmp/premix.wav')
    j = json.loads(re.search(r'\{[^{}]*input_i[^{}]*\}', ff('-i', 'tmp/premix.wav', '-af', 'loudnorm=I=-16:TP=-1.5:print_format=json', '-f', 'null', '-')).group())
    ff('-i', 'tmp/premix.wav', '-af', f"volume={-16-float(j['input_i']):.2f}dB,alimiter=limit=0.80:level=0:attack=3:release=60", '-ar', 48000, '-c:a', 'pcm_s16le', 'audio/mix.wav')

def final(video, son, nom, metas=()):
    a = ['-i', video, '-i', son, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'apad', '-c:a', 'aac', '-b:a', '256k', '-ar', 48000, '-t', DUR, '-movflags', '+faststart', nom]
    ff(*a)

if __name__ == '__main__':
    t = 0
    for p in M['plans']:
        assert abs(p['de'] - t) < 1e-6, p['id']; t = p['a']
    with ThreadPoolExecutor(4) as ex: clips = list(ex.map(plan, M['plans']))
    ff('-f', 'lavfi', '-i', f'color=c=0x101D35:s={W}x{H}:r={FPS}:d=4', '-frames:v', 4 * FPS, *ENC, 'tmp/31_carton.mp4'); clips.append('tmp/31_carton.mp4')
    open('tmp/liste.txt', 'w').write(''.join(f"file '{os.path.basename(c)}'\n" for c in clips))
    # voile bleu nuit en haut (titres), sans toucher au centre
    ff('-f', 'lavfi', '-i', f"color=c=0x101D35:s={W}x{H},format=rgba,geq=r=16:g=29:b=53:a='215*pow(max(0,1-Y/380),1.05)'", '-frames:v', 1, 'tmp/voile.png')
    open('sous-titres.srt', 'w', encoding='utf8').write('\n'.join(f'{i}\n{ts(a,1)} --> {ts(b,1)}\n{x}\n' for i, (a, b, x) in enumerate(cues(), 1)))
    ass('tmp/avec.ass', True); ass('tmp/sans.ass', False)
    def rendu(k):
        ff('-f', 'concat', '-i', 'tmp/liste.txt', '-loop', 1, '-i', 'tmp/voile.png', '-filter_complex',
           f"[0:v][1:v]overlay=shortest=1:enable='lt(t,6)+between(t,10,86)',subtitles=tmp/{k}.ass:fontsdir=polices,fade=t=in:d=0.3,fade=t=out:st=89.3:d=0.7,format=yuv420p",
           '-frames:v', DUR * FPS, '-r', FPS, '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', 18, '-maxrate', '14M', '-bufsize', '28M', '-g', 50,
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f'tmp/{k}.mp4')
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda f: f(), [audio, lambda: rendu('avec'), lambda: rendu('sans')]))
    final('tmp/avec.mp4', 'audio/mix.wav', 'renders/reportage.mp4')
    final('tmp/sans.mp4', 'audio/mix.wav', 'renders/reportage-sans-sous-titres.mp4')
    final('tmp/sans.mp4', 'audio/musique.wav', 'renders/reportage-hatikva-sans-voix.mp4')
    final('tmp/avec.mp4', 'audio/voix.wav', 'renders/reportage-voix-seule.mp4')
