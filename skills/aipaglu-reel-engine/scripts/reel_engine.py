"""AI Paglu reel engine: Python + PIL frames -> ffmpeg, 1080x1920 at 30 fps.
Import with `from reel_engine import *`, write frame(t) -> RGB image, then mock() before render().
Work files (sfx, output) go in the folder you run from. See demo_reel.py for a full example."""
import math, os, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, cv2

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.getcwd(); P = lambda *a: os.path.join(HERE, *a)   # the reel's own work folder
W, H, FPS = 1080, 1920, 30
FLOW = os.environ.get('FLOW_MCP_OUTPUT', os.path.join(os.path.expanduser('~'), 'flow-mcp-out'))
FONTS = os.path.join(SKILL, 'fonts')
_first = lambda *ps: next((p for p in ps if os.path.exists(p)), os.path.join(FONTS, 'Outfitwght.ttf'))   # Windows font, else the bundled one
clamp = lambda p: max(0.0, min(1.0, p)); lerp = lambda a, b, p: a + (b - a) * p
ease = lambda p: 1 - (1 - clamp(p)) ** 3
def pop(t, at, d=0.22):
    if t < at: return 0.0
    p = clamp((t - at) / d); return p * (1 + 0.18 * math.sin(p * math.pi))
def fade(t, a, b, d=0.2): return clamp((t - a) / d) * clamp((b - t) / d)

_fc = {}
def font(size, w=800, kind='out'):
    size = max(2, int(size)); k = (size, w, kind)
    if k not in _fc:
        path = {'out': os.path.join(FONTS, 'Outfitwght.ttf'), 'big': os.path.join(FONTS, 'BigShouldersDisplaywght.ttf'),
                'mono': _first('C:/Windows/Fonts/consolab.ttf'), 'comic': _first('C:/Windows/Fonts/comicbd.ttf'),
                'impact': _first('C:/Windows/Fonts/impact.ttf', os.path.join(FONTS, 'BigShouldersDisplaywght.ttf'))}[kind]
        f = ImageFont.truetype(path, size)
        if kind in ('out', 'big'): f.set_variation_by_axes([w])
        _fc[k] = f
    return _fc[k]
def tw(d, s, f): return d.textlength(s, font=f)

def flow_img(rel, cover=True):
    """Flow 1530x2720 output with the Gemini sparkle inpainted, scaled to the reel frame"""
    im = cv2.imread(os.path.join(FLOW, rel)); h, w = im.shape[:2]; m = np.zeros((h, w), np.uint8)
    cv2.circle(m, (int(.832 * w), int(.901 * h)), int(.045 * w), 255, -1)
    im = Image.fromarray(cv2.cvtColor(cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))
    return im.resize((W, H), Image.LANCZOS) if cover else im

def kb(img, t, t0, dur, z0=1.0, z1=1.08, fx=0.5, fy=0.5):
    """Ken Burns crop of a W x H image"""
    z = lerp(z0, z1, clamp((t - t0) / dur)); hw, hh = W / 2 / z, H / 2 / z
    cx = lerp(W / 2, W * fx, (z - 1) / max(0.001, z1 - 1) if z1 > 1 else 0); cy = lerp(H / 2, H * fy, (z - 1) / max(0.001, z1 - 1) if z1 > 1 else 0)
    cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
    return img.resize((W, H), Image.BILINEAR, box=(cx - hw, cy - hh, cx + hw, cy + hh))

def paste_fit(fr, im, box, op=1.0, radius=0):
    x0, y0, x1, y1 = [int(v) for v in box]; w, h = x1 - x0, y1 - y0
    s = max(w / im.width, h / im.height); im2 = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l, t = (im2.width - w) // 2, (im2.height - h) // 2; im2 = im2.crop((l, t, l + w, t + h)).convert('RGBA')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=int(255 * op)); im2.putalpha(m)
    fr.alpha_composite(im2, (x0, y0))

def render(frame_fn, dur, voice, out):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); n = int(dur * FPS)
    ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', voice, '-af', 'apad', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium',
                           '-c:a', 'aac', '-b:a', '192k', '-t', f'{n / FPS:.3f}', out], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(frame_fn(i / FPS).tobytes())
        if i % 300 == 0: print(i, '/', n, flush=True)
    ff.stdin.close()
    if ff.wait(): raise RuntimeError('ffmpeg failed, see the message above')
    print('done', out)

def mock(frame_fn, ts, out):
    ims = [frame_fn(t).resize((360, 640), Image.LANCZOS) for t in ts]
    sheet = Image.new('RGB', (370 * len(ims) - 10, 640), 'white')
    for i, im in enumerate(ims): sheet.paste(im, (i * 370, 0))
    sheet.save(out, quality=88); print('mock ok', out)

# ---------- attention-hook motion (punch-in zoom, shake, flash, pop headlines) shared by reels 3-6 ----------
_hindi = {}
def hfont(size):
    """Devanagari-capable bold font"""
    size = int(max(2, size))
    if size not in _hindi:
        p = next((p for p in ('C:/Windows/Fonts/Nirmala.ttc', 'C:/Windows/Fonts/NirmalaB.ttf', '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf') if os.path.exists(p)), None)
        if not p: raise RuntimeError('No Devanagari font found: install Noto Sans Devanagari and add its path in hfont()')
        _hindi[size] = ImageFont.truetype(p, size, index=1 if p.endswith('.ttc') else 0)
    return _hindi[size]

def cam(img, z, dx=0, dy=0, fy=0.45):
    hw, hh = W / 2 / z, H / 2 / z; cx, cy = W / 2 + dx, H * fy + (H / 2 - H * fy) / z + dy
    cx = min(max(cx, hw), W - hw); cy = min(max(cy, hh), H - hh)
    return img.crop((int(cx - hw), int(cy - hh), int(cx + hw), int(cy + hh))).resize((W, H), Image.BILINEAR)

def outline_text(d, xy, text, f, fill, stroke=10, anchor='mm'):
    d.text(xy, text, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))

def hook_intro(img, t, hits, end, heads, fy=0.45):
    """img: W x H hook still. hits: times of boom+flash+shake. end: whip-zoom out time.
       heads: [(t0, [(text, size, colour, y, hindi?), ...]), ...] headline sets, each set replaces the previous"""
    z = lerp(1.38, 1.0, ease(clamp(t / 0.32))) if t < 0.32 else lerp(1.0, 1.07, clamp((t - 0.32) / max(1, end)))
    sx = sy = 0.0
    for h in hits:
        if t >= h:
            k = math.exp(-(t - h) * 9); z += 0.10 * k if h > 0 else 0
            sx += 22 * k * math.sin((t - h) * 70); sy += 16 * k * math.cos((t - h) * 55)
    if t > end - 0.22: z *= lerp(1.0, 1.6, ease(clamp((t - (end - 0.22)) / 0.22)))
    fr = cam(img, z, sx, sy, fy).convert('RGBA'); d = ImageDraw.Draw(fr)
    cur = None
    for t0, lines in heads:
        if t >= t0: cur = (t0, lines)
    if cur:
        s = lerp(1.18, 1.0, ease(t / 0.25)) if cur[0] == 0 else max(pop(t, cur[0]), 0.01)   # first headline is readable from frame 1
        for text, size, col, y, hin in cur[1]:
            outline_text(d, (540, y), text, hfont(size * s) if hin else font(size * s, kind='impact'), col)
    for h in hits:
        a = 0.35 if h == 0 else 0.5                      # a soft flash at 0 s, so frame 1 is not washed out
        if h <= t < h + 0.16: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), a * (1 - (t - h) / 0.16))
    if t > end - 0.12: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), clamp((t - (end - 0.12)) / 0.12))
    return fr

def mix_sfx(voice, out, booms=(), whooshes=(), gain_b=0.8, gain_w=0.7):
    """voice + synthesized boom/whoosh hits at given seconds"""
    os.makedirs(P('sfx'), exist_ok=True)
    if not os.path.exists(P('sfx', 'boom.wav')):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'aevalsrc=0.9*sin(2*PI*(45+90*exp(-t*18))*t)*exp(-t*4.5)+0.35*(random(0)*2-1)*exp(-t*28):s=44100:d=0.9', '-ac', '2', P('sfx', 'boom.wav')], check=True)
    if not os.path.exists(P('sfx', 'whoosh.wav')):
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'aevalsrc=(random(0)*2-1)*sin(PI*t/0.5)*sin(PI*t/0.5)*0.7:s=44100:d=0.5', '-af', 'bandpass=f=1800:w=2500,volume=2.2', '-ac', '2', P('sfx', 'whoosh.wav')], check=True)
    ins, fl, n = ['-i', voice], [], 1
    for kind, ts, g in (('boom', booms, gain_b), ('whoosh', whooshes, gain_w)):
        for tt in ts:
            ins += ['-i', P('sfx', kind + '.wav')]; ms = int(tt * 1000); fl.append(f'[{n}]adelay={ms}|{ms},volume={g}[s{n}]'); n += 1
    fl.append('[0]aformat=channel_layouts=stereo[v]'); fl.append('[v]' + ''.join(f'[s{i}]' for i in range(1, n)) + f'amix=inputs={n}:normalize=0:duration=first')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fl), '-ar', '44100', out], check=True)

def check_mark(d, cx, cy, r, ok, k=1.0):
    """green tick or red cross in a filled circle"""
    if k <= 0: return
    r = r * k; col = (34, 170, 90) if ok else (220, 40, 40)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (255,), outline=(255, 255, 255, 255), width=max(2, int(r / 8)))
    w = max(3, int(r / 4))
    if ok: d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .5, cy - r * .4)], fill=(255, 255, 255, 255), width=w, joint='curve')
    else:
        d.line([(cx - r * .4, cy - r * .4), (cx + r * .4, cy + r * .4)], fill=(255, 255, 255, 255), width=w)
        d.line([(cx - r * .4, cy + r * .4), (cx + r * .4, cy - r * .4)], fill=(255, 255, 255, 255), width=w)

def caption_bar(fr, t, caps, f, fg, bg, y=1690, edge=None):
    """caps: [(t0, text|None), ...]"""
    c = next((a for a, b in zip(caps, caps[1:]) if a[0] <= t < b[0]), None)
    if not c or not c[1]: return
    d = ImageDraw.Draw(fr); w = tw(d, c[1], f)
    d.rounded_rectangle([W / 2 - w / 2 - 26, y - 46, W / 2 + w / 2 + 26, y + 46], radius=18, fill=bg, outline=edge, width=4 if edge else 0)
    d.text((W / 2, y), c[1], font=f, fill=fg, anchor='mm')

# ---------- re-voicing: map a new take onto visuals timed for an old take ----------
def make_warp(old_json, new_json, extra=()):
    """returns (new_t -> old_t, old_t -> new_t) piecewise-linear maps anchored on matching words"""
    import difflib, re, bisect
    norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    o = json.load(open(old_json)); n = json.load(open(new_json))
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in o], b=[norm(w) for _, w in n], autojunk=False)
    pts = [(0.0, 0.0)]
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            to, tn = o[a + k][0], n[b + k][0]
            if tn > pts[-1][0] + 0.05 and to > pts[-1][1] + 0.05: pts.append((tn, to))
    for tn, to in extra:
        pts = [p for p in pts if p[0] < tn - 0.05 and p[1] < to - 0.05] + [(tn, to)] + [p for p in pts if p[0] > tn + 0.05 and p[1] > to + 0.05]
    def f(t, src=0, dst=1):
        xs = [p[src] for p in pts]; i = bisect.bisect_right(xs, t) - 1
        if i >= len(pts) - 1: return pts[-1][dst] + (t - pts[-1][src])
        a, b = pts[i], pts[i + 1]; return a[dst] + (t - a[src]) * (b[dst] - a[dst]) / (b[src] - a[src])
    return (lambda t: f(t, 0, 1)), (lambda t: f(t, 1, 0))

# ---------- keying, cards and covers ----------
def key_green(im):
    """still on a green background -> RGBA with the green removed and its spill cleaned"""
    a = np.asarray(im.convert('RGB')).astype(np.int16); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.clip((g - np.maximum(r, b) - 25) * 6, 0, 255).astype(np.uint8)
    a[..., 1] = np.where(g > np.maximum(r, b), np.maximum(r, b), g)
    out = Image.fromarray(a.astype(np.uint8)).convert('RGBA'); out.putalpha(Image.fromarray(255 - m).filter(ImageFilter.GaussianBlur(1)))
    return out

def fit_font(d, text, size, max_w, w=900, kind='out'):
    """largest font up to `size` that keeps text within max_w"""
    f = font(size, w, kind)
    while tw(d, text, f) > max_w and size > 18: size -= 2; f = font(size, w, kind)
    return f

def pill(d, cy, text, bg, fg=(255, 255, 255), size=52, cx=540, max_w=920):
    f = fit_font(d, text, size, max_w); w = tw(d, text, f) + 80; h = int(f.size * 1.75)
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=h // 2, fill=bg + (255,), outline=(255, 255, 255, 255), width=4)
    d.text((cx, cy), text, font=f, fill=fg + (255,), anchor='mm')

def tool_card(fr, t, at, name, whats_new, who, source, accent=(26, 115, 232)):
    """the 'tool is the hero' beat: NEW badge, tool name, what is new, who gets it, source"""
    if t < at: return
    dy = int((1 - ease((t - at) / 0.3)) * 500); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([80, 520, 1000, 1180], radius=48, fill=(255, 255, 255, 255), outline=accent + (255,), width=8)
    pill(d, 520, 'NEW', (230, 45, 50), size=54)
    d.text((540, 680), name, font=fit_font(d, name, 100, 840), fill=(15, 15, 20, 255), anchor='mm')
    for y, s, sz, col in ((820, whats_new, 58, accent), (930, who, 48, (60, 60, 70)), (1090, 'Source: ' + source, 36, (120, 120, 130))):
        d.text((540, y), s, font=fit_font(d, s, sz, 840, 700), fill=col + (255,), anchor='mm')
    fr.alpha_composite(lay.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, -dy)))

def test_chip(fr, tool, passed, done, total, y=300):
    """live score chip: TESTING: <tool>  2/3"""
    d = ImageDraw.Draw(fr); pill(d, y, f'TESTING: {tool}  {passed}/{total}', (34, 170, 90) if passed == done else (220, 120, 20), size=46)

def stamp(fr, t, at, text, y=1000, col=(225, 40, 45), angle=-10):
    """rotated rubber stamp that slams in"""
    if t < at: return
    k = lerp(2.0, 1.0, ease((t - at) / 0.18)); f = font(120 * k, kind='impact'); d0 = ImageDraw.Draw(fr); w, h = int(tw(d0, text, f)) + 90, int(180 * k)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=20, fill=(255, 255, 255, 235), outline=col + (255,), width=12); d.text((w / 2, h / 2), text, font=f, fill=col + (255,), anchor='mm')
    im = im.rotate(-angle, expand=True, resample=Image.BICUBIC)
    if im.width > 1000: im = im.resize((1000, int(im.height * 1000 / im.width)), Image.LANCZOS)
    fr.alpha_composite(im, ((W - im.width) // 2, int(y - im.height / 2)))

def cover(bg, badge, title, sub, out, badge_bg=(230, 45, 50)):
    """world cover: bg is the reel's world with the avatar in it. Everything stays inside the grid crop (y 285-1635)."""
    fr = bg.convert('RGB').resize((W, H), Image.LANCZOS).convert('RGBA'); g = Image.new('L', (1, H), 0)
    for y in range(H): g.putpixel((0, y), int(190 * clamp((y - 1050) / 350)))
    fr.alpha_composite(Image.merge('RGBA', [Image.new('L', (W, H), 0)] * 3 + [g.resize((W, H))])); d = ImageDraw.Draw(fr)
    pill(d, 330, badge, badge_bg, size=48); outline_text(d, (540, 1330), title, fit_font(d, title, 150, 960, kind='impact'), (255, 214, 0), stroke=12)
    pill(d, 1490, sub, (26, 115, 232), size=48); os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); fr.convert('RGB').save(out, quality=92); print('cover', out)
