# Plan 1 : clip 1 garde dans l'ordre, ralenti tant que la camera est fixe ; le phare reste eteint (image A) jusqu'a « it woke up ».
import numpy as np, subprocess, sys
from PIL import Image
from scipy import ndimage as nd
clip, imgA, sortie = sys.argv[1:4]
ALLUME, FIN, S0 = 2.72, 4.2, 1.18          # seconde d'allumage, duree du plan, instant du clip a l'allumage
W, H, F = 1080, 1920, 30
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', clip, '-vf', f'minterpolate=fps=64:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},unsharp=5:5:0.5:5:5:0', '-t', '3.2', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
V = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); print(V.shape)
A = np.asarray(Image.open(imgA).convert('RGB')).astype(np.float32)
# couleur du clip ramenee a celle de l'image A, mesuree sur la premiere image
g = [(A[..., c].mean() / V[0][..., c].mean()) for c in range(3)]; print('gains', g)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
nuit = np.clip((620 - yy) / 170, 0, 1)      # lampe, faisceau et haut du ciel : image A tant que c'est eteint
nuit = np.maximum(nuit, np.clip((xx - 640) / 120, 0, 1) * np.clip((980 - yy) / 260, 0, 1))
halo = np.exp(-(((xx - 535) / 420) ** 2 + ((yy - 230) / 380) ** 2))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', sortie], stdin=subprocess.PIPE)
for i in range(int(FIN * F)):
    t = i / F
    s = t * S0 / ALLUME if t < ALLUME else S0 + (t - ALLUME) * .92
    im = V[min(int(s * 64), len(V) - 1)].astype(np.float32)
    u = t - ALLUME
    if u < .30:                              # clignote une fois avant de rester allume
        on = 0. if u < 0 else (.75 if u < .07 else .15 if u < .16 else (u - .16) / .14)
        m = (nuit * (1 - on))[..., None]
        im = im * (1 - m) + A * m
    if 0 <= u < .9:
        im = im + (halo * 95 * np.exp(-u / .22) * (0 if .07 <= u < .16 else 1))[..., None] * np.array([1, .78, .42], np.float32)
    p.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
