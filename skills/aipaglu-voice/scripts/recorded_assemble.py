# Build a tight voice track from raw recording(s): keep only the chunks mapped to script lines,
# shorten pauses (inside a line max 0.25 s, between lines 0.35 s), fade each chunk 15 ms, normalise loudness,
# and write timing.json in the same shape the renderers already read.
# usage: python -I recorded_assemble.py spec.json out.wav timing.json
import json, os, subprocess, sys, tempfile

spec = json.load(open(sys.argv[1], encoding='utf-8'))
out_wav, out_json = sys.argv[2], sys.argv[3]
SR, IN_GAP, LINE_GAP, PAD = 48000, 0.25, 0.35, 0.04
tmp = tempfile.mkdtemp()
parts, timing, t = [], [], 0.0

def piece(src, a, b, name):
    p = os.path.join(tmp, name)
    d = b - a + 2 * PAD
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(max(0, a - PAD)), '-t', str(d), '-i', src, '-ac', '1', '-ar', str(SR),
                    '-af', f'afade=t=in:d=0.015,afade=t=out:st={max(0, d - 0.015)}:d=0.015', p], check=True)
    return p, d

def silence(sec, name):
    p = os.path.join(tmp, name)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono', '-t', f'{sec:.3f}', p], check=True)
    return p

n = 0
for li, line in enumerate(spec['lines']):
    src = line.get('src', spec['src'])
    chunks = {c['i']: c for c in json.load(open(src.replace('.wav', '-chunks.json'), encoding='utf-8'))}
    start, prev_end = t, None
    for ci in line['chunks']:
        c = chunks[ci]
        if prev_end is not None:
            g = min(IN_GAP, max(0.08, c['s'] - prev_end)); parts.append(silence(g, f's{n}.wav')); n += 1; t += g
        p, d = piece(src, c['s'], c['e'], f'p{n}.wav'); parts.append(p); n += 1; t += d
        prev_end = c['e']
    timing.append({'i': li + 1, 'text': line['text'], 'start': round(start, 3), 'speech': round(t - start, 3)})
    gap = line.get('after', LINE_GAP); parts.append(silence(gap, f's{n}.wav')); n += 1; t += gap

lst = os.path.join(tmp, 'list.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
raw = os.path.join(tmp, 'raw.wav')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', raw], check=True)
# gentle clean-up: rumble high-pass, light compression, loudness to about -16 LUFS for Reels
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af',
                'highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=9',
                '-ar', str(SR), out_wav], check=True)
for k, r in enumerate(timing):
    r['end'] = timing[k + 1]['start'] if k + 1 < len(timing) else round(t, 3)
json.dump({'total': round(t, 3), 'lines': timing}, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'total {t:.2f}s')
for r in timing: print(f"{r['i']:2d} {r['start']:6.2f} ({r['speech']:.2f}s) {r['text']}")
