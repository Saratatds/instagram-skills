"""Turn a reel/short/video into things Claude can read: timestamped frame sheets (eyes) and a timestamped transcript (ears).

usage: python watch_reel.py <url-or-local-file> [--out DIR] [--fps 1] [--model small] [--language hi] [--translate]
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_ROOT = Path.cwd() / "reels"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        sys.exit(f"command failed: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r.stdout


def slug_for(src):
    m = re.search(r"/(?:reel|reels|p|shorts|video)/([A-Za-z0-9_-]+)", src)
    if m:
        return m.group(1)
    return Path(src).stem if Path(src).exists() else re.sub(r"\W+", "-", src)[-40:].strip("-")


def fetch(src, out):
    if Path(src).exists():
        dest = out / ("video" + Path(src).suffix)
        if Path(src).resolve() != dest.resolve():
            shutil.copy(src, dest)
        return dest, {}
    run(["yt-dlp", "-q", "--no-playlist", "-f", "bv*+ba/b", "--merge-output-format", "mp4",
         "--write-info-json", "-o", str(out / "video.%(ext)s"), src])
    info = {}
    info_file = out / "video.info.json"
    if info_file.exists():
        raw = json.loads(info_file.read_text(encoding="utf-8"))
        info = {k: raw.get(k) for k in ("uploader", "channel", "title", "description", "timestamp", "duration",
                                        "view_count", "like_count", "comment_count", "webpage_url")}
        info_file.unlink()
    return next(out.glob("video.*")), info


def frames(video, out, fps):
    sheets = out / "frames"
    sheets.mkdir(exist_ok=True)
    # 1 frame per 1/fps seconds, each stamped with its time, tiled 4x2 per sheet so Claude can read a sheet at a glance.
    font = "fontfile='C\\:/Windows/Fonts/arial.ttf':" if sys.platform == "win32" else ""
    stamp = "drawtext=" + font + "text='%{pts\\:hms}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=4"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video),
         "-vf", f"fps={fps},scale=270:-2,{stamp},tile=4x2:padding=4:color=white",
         "-q:v", "3", str(sheets / "sheet-%02d.jpg")])
    # Also keep each scene cut as its own full-size frame, for close looks at text and detail.
    # Motion-graphic reels change shots with soft transitions, so use a low threshold and drop cuts under 1s apart.
    cuts = out / "cuts"
    cuts.mkdir(exist_ok=True)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "select='gt(scene\\,0.12)',metadata=print",
                          "-an", "-f", "null", "-"], capture_output=True, text=True, errors="replace").stderr
    times = [0.0]
    for t in map(float, re.findall(r"pts_time:([0-9.]+)", log)):
        if t - times[-1] >= 1.0:
            times.append(t)
    for t in times:
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t + 0.2:.2f}", "-i", str(video), "-frames:v", "1",
             "-vf", "scale=540:-2", str(cuts / f"cut-{fmt(t).replace(':', 'm').replace('.', 's')}.jpg")])
    return sorted(sheets.glob("*.jpg")), times


def transcribe(video, out, model_name, language, translate):
    audio = out / "audio.wav"
    has_audio = run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                     "-of", "csv=p=0", str(video)]).strip()
    if not has_audio:
        return None, []
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", str(audio)])
    from faster_whisper import WhisperModel

    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segs, info = model.transcribe(str(audio), language=language, task="translate" if translate else "transcribe",
                                  vad_filter=True)
    lines = [(s.start, s.end, s.text.strip()) for s in segs]
    audio.unlink()
    return info.language, lines


def fmt(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out")
    ap.add_argument("--fps", type=float, default=1.0)
    ap.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3; small handles Hindi/Hinglish well")
    ap.add_argument("--language", default=None, help="force a language code, e.g. hi or en; default auto-detect")
    ap.add_argument("--translate", action="store_true", help="transcript in English instead of the spoken language")
    a = ap.parse_args()

    out = Path(a.out) if a.out else DEFAULT_ROOT / slug_for(a.src)
    out.mkdir(parents=True, exist_ok=True)
    video, info = fetch(a.src, out)
    duration = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]))
    sheets, cuts = frames(video, out, a.fps)
    lang, lines = transcribe(video, out, a.model, a.language, a.translate)

    md = [f"# {info.get('uploader') or slug_for(a.src)}: {slug_for(a.src)}", "",
          f"- source: {info.get('webpage_url') or a.src}",
          f"- duration: {duration:.1f}s, scene cuts: {len(cuts)} (about one every {duration / max(len(cuts), 1):.1f}s) at "
          + ", ".join(fmt(t) for t in cuts)]
    for k in ("view_count", "like_count", "comment_count"):
        if info.get(k) is not None:
            md.append(f"- {k.replace('_count', 's')}: {info[k]:,}")
    md += [f"- audio language: {lang or 'no audio'}", "",
           "## Caption", "", (info.get("description") or "(not available)").strip(), "",
           f"## Transcript ({'English translation' if a.translate else 'as spoken'})", ""]
    md += [f"- [{fmt(s)}-{fmt(e)}] {t}" for s, e, t in lines] or ["(no speech)"]
    md += ["", "## Files", "",
           f"- frame sheets (1 frame every {1 / a.fps:g}s, 8 per sheet, time stamped top-left): `frames/`",
           "- one full frame per scene cut: `cuts/` (file name = cut time, e.g. cut-0m08s3 = 0:08.3)", f"- video: `{video.name}`"]
    (out / "transcript.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps({"out": str(out), "duration": round(duration, 1), "sheets": len(sheets), "cuts": len(cuts),
                      "language": lang, "lines": len(lines)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
