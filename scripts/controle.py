#!/usr/bin/env python3
"""controle.py "DOSSIER/Part N" : contrôle avant publication. Sort 1 si un point bloque. Produit controle.jpg (planche à REGARDER)."""
import sys,os,re,glob,json,subprocess as sp
d=sys.argv[1];K=[];I=[]
def run(*a): return sp.run(a,capture_output=True,text=True)
ok=lambda c,m:(I if c else K).append(m)
b=open(f'{d}/text.txt',encoding='utf-8-sig').read().replace('\r','');t=re.search(r'TITLE\n(.+)',b).group(1).strip();ds=re.search(r'DESCRIPTION\n(.+?)\n\nVOICE',b,re.S)
ok(len(t)<=100,f'titre {len(t)}/100');ok(bool(ds),'description');ok('made with AI' in b,'mention de la voix IA')
F=glob.glob(f'{d}/Part *.mp4')
if not F: K.append('vidéo absente')
else:
    f=F[0];j=json.loads(run('ffprobe','-v','error','-count_packets','-show_streams','-show_format','-of','json',f).stdout);v=[s for s in j['streams'] if s['codec_type']=='video'][0];a=[s for s in j['streams'] if s['codec_type']=='audio']
    D=float(j['format']['duration']);n=int(v['nb_read_packets'])
    ok((v['width'],v['height'])==(1080,1920),f"format {v['width']}x{v['height']}");ok(30<=D<=90,f'durée {D:.1f} s (30 à 90)');ok(abs(n/30-D)<.15,f'{n} images à 30 i/s');ok(bool(a),'son présent');ok(os.path.getsize(f)<100e6,f'poids {os.path.getsize(f)/1e6:.0f} Mo (< 100)')
    e=run('ffmpeg','-v','error','-i',f,'-f','null','-').stderr;ok(not e.strip(),f'décodage {e[:80] or "sans erreur"}')
    o=run('ffmpeg','-hide_banner','-i',f,'-vf','blackdetect=d=0.7:pix_th=0.06,freezedetect=n=0.0006:d=2.5','-af','ebur128=peak=true,silencedetect=n=-45dB:d=3','-f','null','-').stderr
    lu=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]);ok(-20<=lu<=-12,f'volume {lu} LUFS (-20 à -12)')
    ok('black_start' not in o,"pas d'écran noir");ok('freeze_start' not in o,"pas d'image figée");ok('silence_start' not in o,'pas de silence de plus de 3 s')
    run('ffmpeg','-y','-loglevel','error','-i',f,'-vf','fps=1/2,scale=216:-1,tile=10x5','-frames:v','1','controle.jpg')
print('\n'.join('OK      '+x for x in I));print('\n'.join('BLOQUE  '+x for x in K));print('RESULTAT :','A CORRIGER' if K else 'BON (regarder controle.jpg et faire écouter avant de publier)');sys.exit(bool(K))
