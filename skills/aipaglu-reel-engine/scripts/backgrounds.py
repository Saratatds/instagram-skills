# Subtle code-drawn animated backgrounds (no photos). All return an RGB 1080x1920 frame for time t.
# Base = "Dark Tech Keynote" stage. Motifs borrowed from Lemo-Opuscar styles:
#   flow  = Flow-field Wind Lines (calm teal streamlines with travelling comet strokes)
#   dots  = Firefly Pointillism (warm points that gather into an outline, then scatter)
#   xray  = Security X-ray (a slow scan band reveals what is hidden inside a chat)
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
TEAL = (38, 196, 182); CREAM = (246, 238, 220)

def _stage_base():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    r = np.sqrt((x - .5) ** 2 + ((y - .28) * .7) ** 2)
    lift = np.clip(1 - r * 1.6, 0, 1) ** 2
    base = np.stack([12 + 10 * lift, 13 + 12 * lift, 15 + 13 * lift], -1) + np.zeros((H, W, 1))
    im = Image.fromarray(base.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, 'RGBA')
    for i, gx in enumerate(range(0, W, 48)): d.line([gx, 0, gx, H], fill=(255, 255, 255, 14 if i % 4 else 22))
    for i, gy in enumerate(range(0, H, 48)): d.line([0, gy, W, gy], fill=(255, 255, 255, 14 if i % 4 else 22))
    return im
BASE = _stage_base()

def stage(t):
    im = BASE.copy()
    gx = W * (.5 + .28 * math.sin(t * .11)); gy = H * (.42 + .1 * math.cos(t * .07))
    glow = Image.new('L', (W, H), 0); ImageDraw.Draw(glow).ellipse([gx - 380, gy - 380, gx + 380, gy + 380], fill=34)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    im.paste(Image.new('RGB', (W, H), TEAL), (0, 0), glow)
    return im

# ---- flow field ----
def _field(x, y, t):
    a = math.sin(x * .0042 + t * .05) + math.cos(y * .0031 - t * .04) + .6 * math.sin((x + y) * .0023 + t * .03)
    return math.cos(a * 1.3), math.sin(a * 1.3)

rng = np.random.default_rng(7)
SEEDS = [(gx + rng.uniform(-20, 20), gy + rng.uniform(-20, 20)) for gx in range(-40, W + 40, 64) for gy in range(-40, H + 40, 64)]
def flow(t, op=1.0):
    im = stage(t); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for k, (sx, sy) in enumerate(SEEDS):
        pts = [(sx, sy)]; x, y = sx, sy
        for _ in range(16):
            vx, vy = _field(x, y, t); x += vx * 9; y += vy * 9; pts.append((x, y))
        d.line(pts, fill=CREAM + (int(16 * op),), width=1)
        ph = (t * .35 + k * .137) % 1; i = int(ph * (len(pts) - 4))
        d.line(pts[i:i + 4], fill=TEAL + (int(95 * op),), width=2)
    return Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB')

# ---- firefly points ----
N = 1400
P0 = np.c_[rng.uniform(0, W, N), rng.uniform(0, H, N)]
PH = rng.uniform(0, 6.28, N); SZ = rng.uniform(.6, 1.0, N)
def bag_outline(cx=W / 2, cy=1240, s=1.0):
    pts = []
    for u in np.linspace(0, 1, 420, endpoint=False):  # body rounded rect
        per = u * 4
        if per < 1: p = (-260 + 520 * per, -170)
        elif per < 2: p = (260, -170 + 340 * (per - 1))
        elif per < 3: p = (260 - 520 * (per - 2), 170)
        else: p = (-260, 170 - 340 * (per - 3))
        pts.append(p)
    for u in np.linspace(0, math.pi, 120): pts.append((-120 + 240 * (1 - (math.cos(u) + 1) / 2), -170 - 90 * math.sin(u)))  # handle
    pts = np.array(pts) * s + [cx, cy]
    idx = rng.integers(0, len(pts), N); return pts[idx] + rng.normal(0, 3, (N, 2))
BAG = bag_outline()
def dots(t, gather=0.0, op=1.0):
    im = stage(t).convert('RGBA'); g = 1 - (1 - max(0, min(1, gather))) ** 3
    drift = np.c_[np.sin(t * .2 + PH) * 30, np.cos(t * .17 + PH * 1.3) * 40]
    pos = (P0 + drift) * (1 - g) + BAG * g
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    br = (.55 + .45 * np.sin(t * 1.3 + PH)) * op
    for (x, y), b, s in zip(pos, br, SZ):
        r = 2.2 * s + (1 - g) * 1.5; col = (242, 214, 150) if g > .5 else (226, 214, 170)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (int(150 * b),))
    glow = lay.filter(ImageFilter.GaussianBlur(6))
    im.alpha_composite(glow); im.alpha_composite(lay)
    return im.convert('RGB')

# ---- x-ray chat ----
def xray(t, op=1.0):
    im = stage(t).convert('RGBA'); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rows = [(140, 0.55), (420, 0.7), (140, 0.5), (420, 0.62), (140, 0.66), (420, 0.45), (140, 0.6), (420, 0.7), (140, 0.4), (420, 0.58)]
    scan = (t * 140) % (H + 400) - 200
    for i, (x0, w) in enumerate(rows):
        y = 180 + i * 172; x1 = x0 + W * w * .62
        d.rounded_rectangle([x0, y, x1, y + 96], radius=40, outline=CREAM + (int(26 * op),), width=2)
        near = max(0, 1 - abs((y + 48) - scan) / 260)
        if near > 0:  # hidden data revealed by the scan: redaction bars
            for j in range(2):
                bx = x0 + 34 + j * 150; d.rounded_rectangle([bx, y + 34, bx + 120 - j * 30, y + 62], radius=8, fill=TEAL + (int(110 * near * op),))
    band = Image.new('L', (W, H), 0); ImageDraw.Draw(band).rectangle([0, scan - 60, W, scan + 60], fill=int(40 * op))
    band = band.filter(ImageFilter.GaussianBlur(40)); im.paste(Image.new('RGBA', (W, H), TEAL + (255,)), (0, 0), band)
    ImageDraw.Draw(lay).line([0, scan, W, scan], fill=TEAL + (int(70 * op),), width=2)
    im.alpha_composite(lay)
    return im.convert('RGB')
