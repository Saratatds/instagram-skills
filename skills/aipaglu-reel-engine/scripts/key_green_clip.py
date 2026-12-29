"""Key a green-screen clip into RGBA PNG frames.  python key_green_clip.py in.mp4 outdir"""
import sys, os, subprocess, numpy as np
from PIL import Image
from scipy import ndimage
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
w, h = 720, 1280
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={w}:{h},fps=30',
                      '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
i = 0
while True:
    buf = p.stdout.read(w * h * 3)
    if len(buf) < w * h * 3: break
    a = np.frombuffer(buf, np.uint8).reshape(h, w, 3).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = g - np.maximum(r, b)
    bm = ((d > 22) & (g > 105)).astype(np.float32)
    sm = lambda x: ndimage.gaussian_filter(x, 25)
    den = sm(bm) + 1e-4
    bgmap = np.stack([sm(a[..., c] * bm) / den for c in range(3)], -1)
    dist = np.sqrt(((a - bgmap) ** 2).sum(-1))
    al = np.clip((dist - 22) / 26, 0, 1)
    al = np.where(bm > 0, np.minimum(al, np.clip((dist - 30) / 30, 0, 1)), al)
    al = np.where(g > 100, np.minimum(al, np.clip(1 - (d - 14) / 20, 0, 1)), al)
    # keep only the biggest solid region (the person + props), drop specks
    m = al > 0.5
    lab, n = ndimage.label(m)
    if n:
        sizes = ndimage.sum(m, lab, range(1, n + 1))
        keep = np.isin(lab, [k + 1 for k, s in enumerate(sizes) if s > 300])
        keep = ndimage.binary_dilation(keep, iterations=3)
        al = al * keep
    al[h - 40:, w - 90:] = 0  # Veo watermark corner
    al = ndimage.gaussian_filter(al, 0.7)
    # despill
    g2 = np.minimum(g, np.maximum(r, b) + 6)
    rgb = np.stack([r, np.where(al < 0.98, g2, g), b], -1)
    img = np.dstack([rgb, al * 255]).clip(0, 255).astype(np.uint8)
    Image.fromarray(img, 'RGBA').save(f'{out}/{i:04d}.png', compress_level=1)
    i += 1
print(out, i, 'frames')
