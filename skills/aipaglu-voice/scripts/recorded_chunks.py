# Split a recording into speech chunks at pauses and label each chunk with a rough transcript.
# usage: python -I recorded_chunks.py in.wav out.json [min_pause=0.35]
import json, re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
minp = float(sys.argv[3]) if len(sys.argv) > 3 else 0.35
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout)
err = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', f'silencedetect=n=-32dB:d={minp}', '-f', 'null', '-'], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', err)]
# speech = gaps between silences
edges, t = [], 0.0
for a, b in zip(ss, se + [dur] * (len(ss) - len(se))):
    if a - t > 0.08: edges.append((t, a))
    t = b
if dur - t > 0.08: edges.append((t, dur))
m = WhisperModel('small', device='cpu', compute_type='int8')
chunks = []
for i, (a, b) in enumerate(edges):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(max(0, a - 0.05)), '-to', str(b + 0.05), '-i', src, '-ac', '1', '-ar', '16000', '_c.wav'], check=True)
    segs, _ = m.transcribe('_c.wav', language='en', beam_size=3)
    txt = ' '.join(s.text.strip() for s in segs)
    chunks.append({'i': i, 's': round(a, 2), 'e': round(b, 2), 'txt': txt})
    print(f'{i:3d} {a:6.2f}-{b:6.2f} ({b - a:4.2f}s) {txt}')
json.dump(chunks, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
