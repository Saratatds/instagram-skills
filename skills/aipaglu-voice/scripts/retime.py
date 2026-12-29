"""Put a finished reel on a new voice take without redoing its timings.
The reel is a Python module with frame(t). Old and new takes need words.py JSON files.
usage: python retime.py reel_module old-words.json new-words.json new-voice.wav mock|full out.mp4
Lip-synced face clips must read real time, not old time: in the reel module, read REAL[0] for those (retime sets module.REAL)."""
import importlib, json, os, subprocess, sys
sys.path[:0] = [os.getcwd(), os.environ.get('REEL_ENGINE', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'aipaglu-reel-engine', 'scripts'))]
from reel_engine import *
mod, old, new, voice, mode, out = sys.argv[1:7]
m = importlib.import_module(mod); m.REAL = [0.0]; to_old, _ = make_warp(old, new)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice], capture_output=True, text=True, check=True).stdout)
end = max(json.load(open(new))[-1][0] + 0.8, dur + 0.2)          # follow the audio: whisper can drop Hindi lines at the end
def frame(t): m.REAL[0] = t; return m.frame(to_old(t))
if mode == 'mock': mock(frame, [end * k / 8 for k in range(8)], out)
else: render(frame, end, voice, out)
