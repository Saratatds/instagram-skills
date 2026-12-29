---
name: aipaglu-reel-studio
description: Use when making, planning or fixing an AI Paglu (@aipaglu_sarat) Instagram reel from an idea, a tool launch, a content sheet or a script, or when the user says "make a reel", "next reel", "reel for this tool" or "which style should this reel be". Start here before any other aipaglu skill.
---

# AI Paglu reel studio

One reel = one idea, one world, one real test. The viewer should understand it at age five.

Read `brand.json` in the work folder first (copy `brand.example.json` from the repo and fill it in with the owner). Ask the owner for anything missing.

## The order of work

| # | Step | Skill | Finished when |
|---|---|---|---|
| 1 | Find what is new and check it | aipaglu-research | Name, date, who gets it and source are written down |
| 2 | Write the script | ig-reel, then ig-human | The script template below is filled |
| 3 | **Owner approves the script** | none | They said yes. Build nothing before this |
| 4 | Pick a world | aipaglu-worlds | Owner chose from pictures, and it differs from the last reel |
| 5 | Run the real test | aipaglu-proof | Screenshots saved, result written down as it happened |
| 6 | Record the voice | aipaglu-voice | Pitch and match checks pass |
| 7 | Make the avatar and pictures | aipaglu-avatar | Hands, props and text checked for AI errors |
| 8 | Build the reel | aipaglu-reel-engine | Mock sheet looks right, then the full render |
| 9 | Make the cover | aipaglu-covers | Readable at thumbnail size |
| 10 | Write the caption | ig-caption | Lint passes |
| 11 | Check and hand over | checklist below | Owner has the files. The owner posts, never you |

For a weekly batch with a reviewer, use aipaglu-reel-agent around these steps.

## Script template (every row is required)

| Time | Beat | Must contain |
|---|---|---|
| 0-3 s | HOOK | The sheet's exact words if a sheet gave a hook |
| 3-8 s | TOOL CARD | Exact tool name, what is new, launch date, who gets it |
| 8-35 s | TEST | One running example. Easy case, then a tricky case |
| next | RESULT | The real score, including anything that failed |
| last 4 s | CTA | One keyword to comment, or one clear ask |

Length 28-55 s. Also give the owner: caption, cover text, what appears on screen for each line, and which facts still need checking.

**What the viewer takes home:** a prompt, a setting or a trick they can use the same day. If you cannot name it, change the idea.

## Decisions that belong to the owner

Hook wording, world, voice change, anything paid (say the credits first), and posting. Ask with pictures or two concrete options.

## Final checklist

- [ ] Frame 1 shows a readable headline
- [ ] Tool name is said and shown in the first 8 seconds
- [ ] Every result on screen came from a real run
- [ ] AI-made pictures say AI VISUAL; invented data says MOCK or EXAMPLE
- [ ] No other person's name, email, phone number or chat is visible
- [ ] Text sits between y=285 and y=1635 on the cover, captions near y=1690 in the reel
- [ ] Hindi and ₹ render as letters, not empty boxes
- [ ] Watched from start to finish with sound
- [ ] Video length matches the audio, with no cut-off last word
