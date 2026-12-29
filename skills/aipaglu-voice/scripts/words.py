# usage: python -I words.py voice/x.wav  -> voice/x-words.json + prints words with times
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, _ = m.transcribe(sys.argv[1], word_timestamps=True, language='en')
out = [(round(w.start, 2), w.word.strip()) for s in segs for w in s.words]
json.dump(out, open(sys.argv[1].replace('.wav', '-words.json'), 'w'))
print(' '.join(f'{t}:{w}' for t, w in out))
