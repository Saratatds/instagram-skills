# AI Paglu Instagram playbook

For any person or AI agent who needs to make content for **@aipaglu_sarat**. Read this once, then open the skill for the step you are on.

**Contents:** [1 The page](#1-the-page) · [2 First hour](#2-your-first-hour) · [3 Making a reel](#3-making-a-reel-start-to-finish) · [4 Reel types](#4-the-reel-types) · [5 Skills](#5-every-skill-and-why-it-matters) · [6 Hooks, motion, sound](#6-hooks-motion-and-sound) · [7 Other formats](#7-other-formats) · [8 Weekly loop](#8-the-weekly-loop) · [9 Rules](#9-the-rules) · [10 Lessons](#10-what-we-learned) · [11 Tools](#11-tools-and-links)

---

## 1. The page

| | |
|---|---|
| Promise | Hype nahi, proof milega. Simple AI tests and AI news |
| Viewer | Someone in India who is curious about AI and new to it |
| Language | About 70% simple English, 30% Hindi in Roman letters |
| Face | Sarat, or a character of Sarat that fits the reel |
| Goal | 5,000 followers by 31 March 2027 (76 on 21 Dec 2026) |

**The idea behind every reel:** take one new tool, give it one everyday problem, test it for real, show what happened.

Example: *Google Translate* + the word *kal* (yesterday or tomorrow) + three tests + a live score. It reached 1,496 views on a page with 76 followers.

## 2. Your first hour

1. **Install the skills.** Follow [README.md](README.md).
2. **Make `brand.json`.** Copy `brand.example.json`, and get the voice ID, face photo and Drive folder from Sarat.
3. **Fill `templates/voice.md`,** so the ig-* skills write in his voice.
4. **Check the engine works.** In an empty folder run `demo_reel.py mock`. You should see six frames with a tool card and a score.
5. **Look at `skills/aipaglu-worlds/examples/`.** These pictures explain the page faster than words.
6. **Try it:** say to Claude, *"Use aipaglu-reel-studio. Make a reel script about [tool]."*

You need Claude Code, Python 3, ffmpeg, and accounts for ElevenLabs and Google Flow. HeyGen is only for a real talking face.

## 3. Making a reel, start to finish

| Step | What you do | Skill |
|---|---|---|
| 1 Idea | Find a new tool or change, check the facts | aipaglu-research |
| 2 Script | Hook, tool card, test, result, CTA | aipaglu-reel-studio, ig-reel, ig-human |
| **STOP** | **Sarat approves the script** | |
| 3 World | Offer 2-3 pictures, he picks | aipaglu-worlds |
| 4 Proof | Run the real test, save the screens | aipaglu-proof |
| 5 Voice | Two takes, trim, word times, voice check | aipaglu-voice |
| 6 Pictures | Character, scenes, short clips | aipaglu-avatar |
| 7 Build | Mock sheet, fix, full render | aipaglu-reel-engine |
| 8 Cover | Avatar in the world + tool name + what's new | aipaglu-covers |
| 9 Caption | First line, body, one ask, tags | ig-caption |
| 10 Hand over | Sarat watches it and posts | |

**A script that works** (28-55 seconds):

> **Hook, 0-3 s:** Just one Hindi word can confuse AI: kal!
> **Tool:** So I tested Google Translate.
> **Easy test:** "Main kal aaunga." I will come tomorrow. Correct!
> **Tricky test:** "Kal train late thi." The train was late yesterday. Correct!
> **Result:** 3 out of 3.
> **CTA:** one keyword to comment, or one person to send it to.

## 4. The reel types

Pictures are in `skills/aipaglu-worlds/examples/`. Full recipes with prompts are in [worlds.md](skills/aipaglu-worlds/references/worlds.md).

| # | Type | Use it when | Views on 21 Dec 2026 |
|---|---|---|---|
| 01 | **3D lab test:** tiny lab-coat Sarat on his real desk | A tool edits or makes something visual | **2,059** |
| 02 | **Newsroom anchor:** 3D Sarat reads the update | A rule or policy changed | 453 |
| 03 | **Cartoon world** + real screenshots | A daily-life mix-up | **1,496** |
| 04 | **Into the comic** | Something boring becomes fun | 249 |
| 05 | **Game show** | Bad prompt against good prompt | 493 |
| 06 | **Calendar explainer** | Work, meetings, time | not posted then |
| 07 | **Dark keynote** + his face on key lines | Advice, wrong way and right way | 268-329 |
| 08 | **Photo + scan HUD** | Can AI find it in this document? | 237-252 |
| 09 | **Cozy 3D** | Warm intro, simple idea | 185-462 |
| 10 | **Silkscreen poster + pixel people** | A comparison in parts | 226-438 |
| 11 | **Robot explainer** (the duck) | How something works, in steps | 1,085, then 538 |
| 12 | **Remotion mascots** | Two products as characters | 321 |
| 13 | **Festival art** | A festival day | 254-761 |
| 14 | **Behind the scenes** | How I made it | 301 |
| 15 | **Avatar explainer** | A term, shown with real web pages | not matched |
| 16 | **Green screen on a real screen** | A stunt, a holiday | not measured |
| 17 | **Credited breakdown** | Other people's viral tests | not measured |
| 19 | **Tool list** | Several tools, one fails | not measured |
| 20 | **Safety warning** | A scam or danger | not measured |
| 21 | **Prompt giveaway** | A prompt people will want | not measured |
| 22 | **Visual gag** | A short loop, no lesson | not measured |

Number 18 was a 15-second AI-director film. Sarat did not like it, so skip it.

**What the numbers hint at:** the top two are real tests with an everyday twist and one bright world. The page is small and each type has few reels, so keep testing. Do not repeat a world from the last three reels.

**In planning, not finished (29 Dec):** *Editor Ki Chutti?*, seven days where Claude edits the same video, one problem a day. Each part must give the viewer something to use that day.

## 5. Every skill, and why it matters

### Our own (made for this page)

| Skill | What it does | Without it |
|---|---|---|
| **aipaglu-reel-studio** | The whole order of work, script template, final checklist. **Start here** | Steps get skipped, reels get built before approval |
| **aipaglu-worlds** | 21 looks with pictures and prompts | Every reel looks the same |
| **aipaglu-voice** | Energetic voice, word times, "is this still him?" check | Dull voice, or one that isn't Sarat |
| **aipaglu-reel-engine** | Code that draws and renders the reel | You start from zero each time |
| **aipaglu-avatar** | Sarat as 3D, cartoon, comic, pixel; talking clips; cut-outs | The face changes from scene to scene |
| **aipaglu-proof** | Real tests, labels, sources, credits | The page loses its one promise |
| **aipaglu-covers** | Two approved cover styles | People scroll past |
| **aipaglu-research** | What to make next, how to study a reel | Ideas that nobody can use |
| **aipaglu-reel-agent** | Weekly plan, review sheet, fixes | Feedback gets lost |
| **aipaglu-festival-art** | Art that draws itself, one craft per day | Festival posts look like stock greetings |
| **reel-eyes** | Lets Claude watch a video: frames + transcript | Claude guesses what is in a reel |
| **animation-styles** | Ten named looks with colours, light and motion | "Make an animation" gives something generic |

### Instagram writing (by Jake Schincariol, MIT)

| Skill | Say this | Why it matters |
|---|---|---|
| **ig-reel** | "Write a reel about..." | 26 hook formulas and a score before you record |
| **ig-caption** | "Write the caption" | The line before "...more" decides who reads on |
| **ig-human** | "Does this sound like AI?" | Removes AI-sounding words |
| **ig-carousel** | "Make a carousel" | Cover and slide text |
| **ig-story** | "What do I put on my story?" | Frames, polls, stickers |
| **ig-plan** | "Plan my week" | What, when, which format |
| **ig-viral** | "What is working in my niche?" | Ranks reels by how far they beat their own page |
| **ig-audit** | "What is working for me?" | Learns from his own numbers |
| **ig-profile** | "Score my profile" | Bio, name, pinned posts |
| **ig-repurpose** | "Turn this video into reels" | A week from one long piece |
| **ig-reply** | "Reply to these comments" | Which comments to answer, and how |
| **ig-comment** | "Comment on this post" | Being seen on other pages |
| **ig-dm** | "What do I send them?" | Delivers the keyword people commented |

These write drafts. A person sends and posts them.

## 6. Hooks, motion and sound

**Hooks that were used**

| Hook | How |
|---|---|
| Punch-in | Zoom from 1.38x to 1x in 0.3 s, flash, shake and boom on the strong word |
| Packed calendar | Blocks fill one by one, a counter climbs, a stamp lands |
| Is this real? | A realistic clip, then "it's made with AI" |
| Jump out | Sarat climbs out of his profile picture |
| One failed | "5 tools, and one failed" |

**Motion:** slow zoom on stills, cards that slide in, stamps that slam, a ring on the proof, ticks and crosses that pop, a prompt that types itself, a live score. Move on the word, then rest.

**Sound:** booms and whooshes on the beats, music under the voice, no sound where a joke needs a pause.

**Captions:** on every line, one short phrase at a time, near the bottom and clear of Instagram's buttons.

## 7. Other formats

| Format | Size | How |
|---|---|---|
| Carousel | 1080x1350, 6 slides | ig-carousel. Cozy 3D look, one example running through all slides |
| Story | 1080x1920, 6 s | ig-story. One bold colour, a drawn poll card, Instagram's real sticker on top |
| News status | 1080x1920 | One fact, one source, one line on why it matters |
| Pinned posts | Reel | Who I am, what this page is, and the best reel |
| Cover | 1080x1920 | aipaglu-covers |
| Comment giveaway | One page | What you need, steps, exact prompt, what went wrong and the fix |

## 8. The weekly loop

Friday: the planner puts the plan in Drive. Claude writes scripts. **Sarat approves.** Claude builds and uploads. The planner marks each reel Approved, Rejected or Changes. Claude fixes until all are approved. Sarat posts. Details: aipaglu-reel-agent.

## 9. The rules

1. **The tool is the hero.** Name, what's new, date, who gets it, then a live test.
2. **Simple enough for a five-year-old.** A calendar, an inbox, a train. No insider words.
3. **Real proof only.** If it failed, show it.
4. **A new world each time.**
5. **Sarat's hooks stay word for word.**
6. **Ask before creative choices,** with pictures.
7. **Scripts are approved before anything is built.**
8. **Mock frames before a full render.**
9. **Say the cost before spending,** apart from normal ElevenLabs takes, which Sarat has cleared.
10. **Only Sarat's own face and voice.** Other people appear in real, credited pictures.
11. **Keep private things private:** no real inbox, chats, phone numbers or keys on screen or in files.
12. **Never post, send or publish for him.**

## 10. What we learned

| What happened | What we do now |
|---|---|
| A meeting reel used a detective board: "very confusing" | Use a calendar. Pick the picture people already know |
| The tool was hidden inside the story | A tool card in the first 8 seconds |
| The anchor "is not even my voice" | No news-reader tags; run the voice check |
| The old voice was dull | eleven_v4 with mood tags |
| Photo backgrounds hid the text | Dark drawn backgrounds, or one clear world |
| Covers showed an open mouth from a video | A proper still with a calm face |
| AI changed the text when animating a screenshot | Film on green, place it on the real screenshot |
| Whisper dropped Hindi words, the end was cut | Reel length follows the audio |
| Files went to the wrong Drive folder | Use the exact link he gave |

## 11. Tools and links

Everything we use, with GitHub links, licences and what is **not** allowed to be copied, is in [SOURCES.md](SOURCES.md).

Quick picks: picture → Google Flow. Voice → ElevenLabs. Talking face → HeyGen. Reel → our engine. Art or 3D → Remotion. Named film style → Lemo-Opuscar. Watching a reel → reel-eyes. Page numbers → vidIQ.
