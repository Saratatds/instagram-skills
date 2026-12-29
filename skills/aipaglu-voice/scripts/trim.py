"""Shorten long pauses in a voice take and convert to 44.1 kHz.  usage: python trim.py take.mp3 voice.wav"""
import subprocess, sys
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', sys.argv[1], '-af', 'silenceremove=stop_periods=-1:stop_duration=0.7:stop_threshold=-42dB', '-ar', '44100', sys.argv[2]], check=True)
dur = lambda p: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout)
print(f'{dur(sys.argv[1]):.1f}s -> {dur(sys.argv[2]):.1f}s')
