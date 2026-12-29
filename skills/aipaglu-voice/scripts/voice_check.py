"""Does this take still sound like the owner?  usage: python voice_check.py new.wav approved1.wav [approved2.wav ...]
Prints median pitch per quarter and the speaker match against approved takes. Needs librosa; the match needs resemblyzer."""
import sys, warnings
warnings.filterwarnings('ignore')
import librosa, numpy as np
def pitch(y, sr):
    f, v, _ = librosa.pyin(y, fmin=70, fmax=400, sr=sr, frame_length=1024); return float(np.nanmedian(f)) if np.any(v) else float('nan')
y, sr = librosa.load(sys.argv[1], sr=16000); mid = pitch(y, sr); q = [pitch(c, sr) for c in np.array_split(y, 4)]
print(f'median pitch {mid:.0f} Hz | per quarter {[round(x) if x == x else None for x in q]}'); ok = 165 <= mid <= 200
print('PITCH', 'OK' if ok else 'OUT OF RANGE (165-200 Hz is the range set for the AI Paglu voice)')
try:
    import torch; _l = torch.load; torch.load = lambda *a, **k: _l(*a, **{**k, 'weights_only': False})
    from resemblyzer import VoiceEncoder, preprocess_wav
except ImportError: print('MATCH skipped: pip install resemblyzer "setuptools<81"'); sys.exit(0 if ok else 1)
enc = VoiceEncoder('cpu', verbose=False); e = enc.embed_utterance(preprocess_wav(sys.argv[1]))
for ref in sys.argv[2:]:
    m = float(e @ enc.embed_utterance(preprocess_wav(ref))); ok &= m >= 0.92; print(f'match {m:.3f} vs {ref}', 'OK' if m >= 0.92 else 'LOW (want 0.92+)')
sys.exit(0 if ok else 1)
