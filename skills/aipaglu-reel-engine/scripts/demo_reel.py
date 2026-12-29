"""Working template: a 12 s tool-test reel. Copy it into the reel's folder and replace the CONTENT block.
usage: python demo_reel.py mock | full [voice.wav]        (no voice = a silent track, for testing)"""
import os, sys, subprocess
sys.path.insert(0, os.environ.get('REEL_ENGINE', os.path.dirname(os.path.abspath(__file__))))
from reel_engine import *
import backgrounds as bg

# ---- CONTENT: every line here comes from the approved script; times come from words.py ----
TOOL, NEW, WHO, SOURCE = 'Example Tool', 'What is new, in 5 words', 'Who gets it', 'official blog, date'
TESTS = [('Easy test', True), ('Tricky test', True), ('Unfair test', False)]            # real results only
T_TOOL, T_TEST, T_END, DUR = 2.6, 5.2, 10.2, 12.0
HEADS = [(0.0, [('ONE WORD', 170, (255, 214, 0), 520, False), ('CONFUSED AI?', 130, (255, 255, 255), 690, False)])]
CAPS = [(0, 'Hook line, exactly as approved'), (T_TOOL, 'Say what the tool is and why it is new'), (T_TEST, 'Now the real test'), (T_END, 'Comment TEST for the prompt'), (DUR, None), (99, None)]
HOOK = Image.new('RGB', (W, H), (40, 60, 120))                                            # use flow_img('Project/scene-01.png')

def frame(t):
    if t < T_TOOL: fr = hook_intro(HOOK, t, [0.0, 1.3], T_TOOL, HEADS)
    else:
        fr = bg.flow(t).convert('RGBA'); d = ImageDraw.Draw(fr)
        if t < T_TEST: tool_card(fr, t, T_TOOL, TOOL, NEW, WHO, SOURCE)
        elif t < T_END:
            step = (T_END - T_TEST) / len(TESTS); done = min(len(TESTS), int((t - T_TEST) / step + 0.4))
            test_chip(fr, TOOL, sum(ok for _, ok in TESTS[:done]), done, len(TESTS))
            for i, (name, ok) in enumerate(TESTS):
                y = 620 + i * 230; d.rounded_rectangle([90, y - 85, 990, y + 85], radius=30, fill=(255, 255, 255, 255))
                d.text((140, y), name, font=font(60, 800), fill=(15, 15, 20, 255), anchor='lm'); check_mark(d, 900, y, 52, ok, pop(t, T_TEST + (i + 0.6) * step))
        else: stamp(fr, t, T_END, f'{sum(ok for _, ok in TESTS)}/{len(TESTS)} PASSED'); pill(d, 1350, 'COMMENT  TEST', (26, 115, 232), size=64)
    caption_bar(fr, t, CAPS, font(46, 700), (255, 255, 255, 255), (0, 0, 0, 210)); return fr.convert('RGB')

if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] == 'mock': mock(frame, [0.1, 1.5, 3.4, 7.0, 9.6, 11.5], P('mock.jpg'))
    else:
        voice = sys.argv[2] if len(sys.argv) > 2 else P('silence.wav')
        if len(sys.argv) < 3: subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(DUR), voice], check=True)
        mix_sfx(voice, P('voice-fx.wav'), booms=[0.0, 1.3, T_END], whooshes=[T_TOOL, T_TEST]); render(frame, DUR, P('voice-fx.wav'), P('out', 'demo.mp4'))
