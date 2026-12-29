# AI Paglu Instagram skills

Everything needed to make reels like [@aipaglu_sarat](https://www.instagram.com/aipaglu_sarat): a playbook, 25 Claude skills, a reel engine and 21 example looks.

**Start with [PLAYBOOK.md](PLAYBOOK.md).** Tool links and licences are in [SOURCES.md](SOURCES.md).

## Install

You need [Claude Code](https://claude.com/claude-code), Python 3 and ffmpeg.

**Windows**

```powershell
powershell -ExecutionPolicy Bypass -File install.ps1
```

**Mac or Linux**

```bash
sh install.sh
```

This copies the skills to `~/.claude/skills`. A skill you already have is left alone. Then:

```
pip install -r requirements.txt
```

Copy `brand.example.json` to `brand.json` in your work folder and fill it in. Restart Claude Code and say:

> Use aipaglu-reel-studio. Make a reel script about [tool].

## Check that it works

In an empty folder:

```
python ~/.claude/skills/aipaglu-reel-engine/scripts/demo_reel.py mock
```

It makes `mock.jpg` with six frames.

## What is inside

| Folder | What |
|---|---|
| `skills/aipaglu-*` | 10 skills made for this page |
| `skills/reel-eyes`, `skills/animation-styles` | Watching videos, ten named looks |
| `skills/ig-*` | 13 Instagram writing skills by Jake Schincariol (MIT) |
| `skills/aipaglu-worlds/examples` | One picture per reel type |
| `templates/voice.md` | Tell the ig-* skills how you write |
| `tools/` | Windows fix for Flow MCP |
| `licenses/` | Licences of the parts made by others |

Tested on Windows 11. The Mac and Linux route has not been tried.
The face, voice and name belong to Sarat. Use your own for your page.
