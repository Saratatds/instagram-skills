---
name: aipaglu-covers
description: Use when an AI Paglu reel needs a cover, thumbnail or first frame, when covers look dark, crowded or alike, or when text is cut off in the Instagram grid.
---

# AI Paglu covers

A stranger should read it in one second at the size of a thumbnail.

## Two approved styles

**World cover (default).** The owner's avatar inside the reel's world, plus:
1. Badge at the top: what is new and the date, `NEW IN GEMINI NOTEBOOK · 8 DEC`
2. Big yellow title, 2-4 words: `BORING PDF → COMIC`
3. Bottom pill naming the tested tool: `TESTED: GOOGLE TRANSLATE`

**Right/wrong cover.** For advice reels: white hook box on top, ✕ card left, ✓ card right, and the owner in the centre holding a prop for the topic.

## Make it

```python
from reel_engine import *      # REEL_ENGINE scripts folder on sys.path
cover(flow_img('Project/scene-09.png'), 'NEW FROM GOOGLE · 8 DEC', 'SAME WORD. 2 DAYS.', 'TESTED: GOOGLE TRANSLATE', 'cover.jpg')
```

`cover()` keeps text inside the grid crop (y 285-1635). Keep the face there too.

## Check

- Shrink it to 200 px wide. Is the title still readable?
- Is the tool's name there?
- Calm face, mouth closed, hands and prop correct.
- Next to the last three covers, does it look different?
- One idea. In the page's numbers up to 21 Dec 2026, bright single-world covers sat at the top and dark ones at 250-330 views. That is a small sample, so treat it as a lean, not a law.

Use Flow for the picture (free). A frame grabbed from a talking video usually has an odd mouth; make a proper still instead.
