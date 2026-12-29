---
name: reel-eyes
description: >-
  Give Claude eyes and ears for video: download an Instagram reel, YouTube
  short or any video link (or a local file) with yt-dlp, cut it into
  timestamped frame sheets with ffmpeg, and transcribe the audio with
  timestamps using Whisper (faster-whisper, local, free). Use when the user
  pastes a reel/short/video link and asks what's in it, why it went viral, for
  the hook, cuts, script, on-screen text or CTA second by second, or wants to
  copy a reel's structure. Runs on this laptop; no credits.
---

# reel-eyes

Claude can't watch video. It can read pictures and text, so this skill turns a video into both:
- **Eyes:** one frame per second, stamped with its time and tiled 8 to a sheet, plus a full frame
  at every scene cut.
- **Ears:** a Whisper transcript with a timestamp on every line.

Everything runs locally. The tools are yt-dlp, ffmpeg and faster-whisper (pip). The first run
downloads the Whisper `small` model (about 480 MB) from Hugging Face; after that it works offline.

## Run it

```bash
python "$HOME/.claude/skills/reel-eyes/scripts/watch_reel.py" "<url or file>"
```

Options:
- `--translate`: write an English transcript of a Hindi or other non-English reel.
- `--language hi`: force the language if auto-detect guesses wrong.
- `--fps 2`: two frames a second, for fast-cut reels.
- `--model medium`: better accuracy, slower.
- `--out DIR`: choose the output folder.

Output goes to `reels/<reel-id>/` in the folder you run it from: `transcript.md` (stats, caption, timed
transcript), `frames/sheet-NN.jpg` and `cuts/`. A one-line JSON summary is printed at the end.

On Windows, run it from a shell with Python 3 on PATH. It takes about 30–90 seconds for a 1-minute
reel on CPU. Use `run_in_background` for anything longer than 2 minutes.

## Then read it

1. Read `transcript.md` first: duration, cut count, caption, and what's said when.
2. Read every `frames/sheet-*.jpg` in order. Each tile has its time in the top-left corner.
3. Open individual `cuts/` frames only when you need to read small on-screen text.
4. Answer from what you actually saw and heard. Give timestamps for each claim (`0:03 cut to the
   demo`). Say when something isn't visible or the audio is unclear, rather than guessing.

## For a breakdown, report

| Time | On screen (shot, text, motion) | Said | Sound |
|---|---|---|---|

Then add: the hook (first 3 seconds), the structure beats, how often it cuts, every place it asks
for a comment, save or follow, and what makes it repeatable.

## Notes

- Private posts, stories and logged-in-only reels won't download. yt-dlp only gets public posts.
- If Instagram blocks the download, update yt-dlp (`pip install -U yt-dlp` or `winget upgrade yt-dlp`)
  and retry once. If it still fails, ask the user to download the reel and pass the file instead.
- Use this to analyse and learn from reels. Don't re-upload other people's videos.
