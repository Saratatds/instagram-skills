---
name: aipaglu-voice
description: Use when recording, fixing or replacing a voiceover for an AI Paglu reel, when a voice sounds dull, flat, robotic or "not like me", when Hindi words are mispronounced or translated, when word timings are needed, or when a finished reel must move to a new voice take.
---

# AI Paglu voice

ElevenLabs `eleven_v4` with the owner's own cloned voice (`elevenlabs_voice_id` in `brand.json`). Use the clone only for the owner's own content.

## Write the text

- Hindi goes in Roman letters: `phir se`, `padhta kaun hai`, `kal`. The model once read फिर से as the English "again".
- Write numbers and versions as words: "five hundred rupees", "six point three".
- Put a tag at each change of mood, not on each sentence.

| Moment | Tag |
|---|---|
| Hook | `[curious]` or `[energetic]`, in the same take as the next sentence |
| Explaining | `[conversational]` or `[energetic]` |
| Setting up the test | `[curious]` or `[mischievous]` |
| It worked | `[happy]` or `[excited]` |
| Joke | `[laughs]` or `[sarcastic]` |
| CTA | `[energetic]` |

Example: `[curious] Did you think this clip was real footage? [excited] Dekho... it's made with AI! [energetic] The rule is simple.`

`[serious]` and `[dramatic]` made a news-reader voice the owner rejected. A short line alone with `[excited]` came out 215-235 Hz and sounded like another person.

## Make it

1. Generate 2 takes. Keep one flow for a week's reels.
2. `python scripts/trim.py take1.mp3 voice.wav` shortens long pauses.
3. `python -I scripts/words.py voice.wav` writes `voice-words.json`, the start time of every word.
4. `python scripts/voice_check.py voice.wav approved.wav` must pass: median pitch 165-200 Hz and match 0.92 or more against a take the owner approved. (Set your own pitch range for another voice.)
5. Listen to it. A drop in the last quarter usually means `[serious]` or "..." lines near the end. Rewrite those lines and record again. Pitch-shifting lowered the match to 0.70-0.85.

Whisper runs in English mode, so it may drop or translate Hindi words. Trust the audio length, never the last word's time.

## Change the voice on a finished reel

`python scripts/retime.py reel_module old-words.json new-words.json new.wav mock sheet.jpg`, then `full out.mp4`. It matches words between the two takes and moves every visual. A lip-synced face must be made again from the new audio, and read `REAL[0]` for its time.

## The owner's own recording

`scripts/recorded_chunks.py` splits a raw recording at pauses, and `scripts/recorded_assemble.py` joins the chosen pieces with tight gaps. Tighten pauses only; ask before speeding up speech.

Needs: ffmpeg, `pip install faster-whisper librosa resemblyzer "setuptools<81"`.
