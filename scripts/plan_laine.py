# Plan « la laine sort de sous la porte » : images du moteur D_debut / D_fin, laine detouree et poussee en trois fois, lumiere sous la porte.
import numpy as np, subprocess, sys, math
from PIL import Image, ImageFilter
from scipy import ndimage as nd
R, sortie = sys.argv[1], sys.argv[2]
A = np.asarray(Image.open(R + '/D_debut.jpg').convert('RGB')).astype(np.float32)
B = np.asarray(Image.open(R + '/D_fin.jpg').convert('RGB')).astype(np.float32)
H, W = A.shape[:2]
d = np.abs(A - B).sum(2); red = (d > 60) & (B[..., 0] - B[..., 1] > 35)
zone = np.zeros((H, W), bool); zone[1060:1215, 180:800] = True
lab, n = nd.label(nd.binary_closing(red & zone, iterations=3)); 
m = lab == (1 + np.argmax(nd.sum(np.ones_like(lab), lab, range(1, n + 1)))); m = nd.binary_fill_holes(m)
rng = np.random.default_rng(7)
fib = nd.gaussian_filter(rng.standard_normal((H, W)), (3.2, .8)); fib /= fib.std()
bord = nd.gaussian_filter(nd.binary_erosion(m, iterations=2).astype(np.float32), 3.2)
alpha = np.clip((bord + .11 * fib - .30) / .34, 0, 1).astype(np.float32) * (bord > .04)
# couleur prolongee au-dela du bord, pour que les fibres restent rouges ; relief adouci
idx = nd.distance_transform_edt(~nd.binary_erosion(m, iterations=4), return_distances=False, return_indices=True)
B = B[idx[0], idx[1]]; grain = nd.gaussian_filter(rng.standard_normal((H, W)), (.7, 2.2)); grain /= grain.std()
B = np.stack([nd.gaussian_filter(B[..., c], 1.0) for c in range(3)], 2) * (1 + .055 * grain[..., None])
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
bas = 1001 + (xx - 230) * 0.0882                      # bas de la porte
F, D = 30, 4.6; N = int(F * D)
e = lambda u: u * u * (3 - 2 * u) if 0 < u < 1 else float(u >= 1)
def avance(t):                                         # trois poussees
    return .30 * e((t - .35) / .55) + .33 * e((t - 1.25) / .55) + .37 * e((t - 2.1) / .75)
x0, x1, y0, y1 = 100, 900, 990, 1330
gx, gy = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', sortie], stdin=subprocess.PIPE)
for i in range(N):
    t = i / F; k = avance(t); v = (avance(t + .04) - avance(t - .04)) / .08
    im = A.copy()
    # lumiere chaude sous la porte, avec une ombre qui passe
    dist = yy - bas
    lum = np.exp(-(np.clip(dist, 0, None) / 26) ** 1.3) * (dist > -1) * np.clip((xx - 190) / 90, 0, 1)
    lum *= .62 + .10 * math.sin(t * 9.1) * math.sin(t * 3.7)
    for c, w in ((520 + 40 * math.sin(t * 1.3), 60), (700 + 40 * math.sin(t * 1.3 + .5), 46)):
        lum *= 1 - .75 * np.exp(-((xx - c) / w) ** 2)
    im += lum[..., None] * np.array([150, 88, 26], np.float32)
    dy, dx, s = -(1 - k) * 196, (1 - k) * 34, .90 + .10 * k
    cx, cy = 490., 1130.
    souple = 5.5 * min(1, abs(v) * 1.1) * np.sin(gx * .021 - t * 13) + 2.2 * (1 - k) * np.sin(gx * .013 + 1)
    sx, sy = (gx - cx - dx) / s + cx, (gy - cy - dy - souple) / s + cy
    al = nd.map_coordinates(alpha, [sy, sx], order=1)
    vis = np.clip((gy - (1001 + (gx - 230) * .0882) - 3) / 3, 0, 1)   # cachee par la porte
    al_v = al * vis
    om = nd.gaussian_filter(nd.shift(al_v, (9, -5), order=1), 9) * .42
    z = im[y0:y1, x0:x1]; z *= (1 - om * (1 - al_v))[..., None]
    col = np.stack([nd.map_coordinates(B[..., c], [sy, sx], order=1) for c in range(3)], 2)
    prof = np.clip((gy - (1001 + (gx - 230) * .0882)) / 60, 0, 1)
    col = col * (.62 + .38 * prof)[..., None] + (1 - prof)[..., None] * np.array([46, 20, 4], np.float32)
    im[y0:y1, x0:x1] = z * (1 - al_v[..., None]) + col * al_v[..., None]
    p.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(N, 'images')
