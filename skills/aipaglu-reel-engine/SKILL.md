---
name: aipaglu-reel-engine
description: Use when building, animating or rendering a vertical reel or a hook in Python for AI Paglu, or when a reel needs a punchy hook, tool card, test score, stamp, captions, sound effects, green-screen keying or a contact sheet of frames before rendering.
---

# AI Paglu reel engine

Python draws each frame with PIL and pipes it to ffmpeg: 1080x1920, 30 fps, H.264. A reel is one function, `frame(t)`, that returns the picture at second `t`.

## Start

1. Copy `scripts/demo_reel.py` into the reel's own work folder.
2. Set `REEL_ENGINE` to this skill's `scripts` folder, so the copy can find the engine.
3. `python demo_reel.py mock` makes `mock.jpg`, six frames side by side. Look at it.
4. Replace the CONTENT block, mock again, and show the owner.
5. `python demo_reel.py full voice.wav` renders `out/demo.mp4`.

Take beat times from `voice-words.json`, so visuals land on words.

## Parts (`scripts/reel_engine.py`)

| Need | Use |
|---|---|
| Hook with zoom, shake, flash, headlines | `hook_intro(img, t, hits, end, heads)` |
| "This tool is new" card | `tool_card(fr, t, at, name, whats_new, who, source)` |
| Live score | `test_chip(fr, tool, passed, done, total)` |
| Slam-in stamp | `stamp(fr, t, at, 'NOT SENT')` |
| Tick or cross | `check_mark(d, x, y, r, ok, pop(t, at))` |
| Subtitles | `caption_bar(fr, t, caps, font, fg, bg)` |
| Slow zoom on a still | `kb(img, t, t0, dur)` |
| Screenshot in a box | `paste_fit(fr, im, box, radius=24)` |
| Rounded label, auto-fit text | `pill(d, y, text, bg)`, `fit_font(...)` |
| Hindi text | `hfont(size)` |
| Flow picture without the sparkle mark | `flow_img('Project/scene-01.png')` |
| Cut out a green-screen still | `key_green(im)` |
| Booms and whooshes | `mix_sfx(voice, out, booms=[...], whooshes=[...])` |
| Check, then render | `mock(...)`, `render(...)` |

Other files: `backgrounds.py` (dark `flow`, `dots`, `xray`), `clip_player.py` (play an mp4 inside a frame), `key_green_clip.py` (green-screen video to PNG frames).

## Rules that came from real mistakes

- Headline set 0 shows from frame 1. Later sets pop in on the voice beats.
- Boom, flash and shake belong on the same word. Two or three hits in a hook are enough.
- Motion happens on story beats. Between beats the frame rests.
- `₹` and emoji are missing in Outfit and Impact. Use `hfont` for `₹`, and draw icons as shapes.
- Test Hindi text in a mock; some letters with `ि` can shape wrongly.
- Flow puts its mark near 83% across and 90% down. `flow_img` paints it out; look at the spot after.
- Render length follows the audio file.

Needs: ffmpeg, `pip install pillow numpy opencv-python scipy`.
