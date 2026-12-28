import json,subprocess,sys
P=[("This lighthouse slept for thirty years.",.25),("Tonight... it woke up.",2.45),("And its light... stops on one little cat. Pepper.",4.45),("He runs to the door. It's locked... from the inside!",8.65),("Then, something slides out. A small piece of red wool.",12.85),("The same red wool... as his own scarf!",17.35),("And slowly... the door opens.",21.35),("Behind it, there is a shadow.",23.75),("With one folded ear. Exactly... like his.",26.0)]
import soundfile as sf,numpy as np
json.dump({"langue":"en","segments":[{"qui":"narrateur","texte":a,"pause":.5} for a,_ in P]},open('p30.json','w'),indent=1)
subprocess.run('cd ../pepper && KOKORO=. python3 ../pepper-videos/scripts/voix.py wav ../pilote/p30.json ../pilote/vb.wav ../pilote/tb.json',shell=True,check=True)
v,sr=sf.read('vb.wav');T=json.load(open('tb.json'))['segments'];o=np.zeros(30*sr);R=[]
for s,(a,t) in zip(T,P):
    x=v[int((s['debut']-.01)*sr):int((s['fin']+.12)*sr)];i=int(t*sr);o[i:i+len(x)]+=x[:len(o)-i];R.append((a,t,round(t+s['fin']-s['debut'],2)))
sf.write('v30.wav',o,sr);json.dump(R,open('t30.json','w'),indent=1)
for r in R:print(*r)
