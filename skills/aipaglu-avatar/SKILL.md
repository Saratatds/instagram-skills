---
name: aipaglu-avatar
description: Use when an AI Paglu reel or cover needs the owner as a 3D, cartoon, comic, pixel or realistic character, a talking or lip-synced face, a HeyGen clip, a Google Flow or Nano Banana picture, a Veo or Omni clip, or a green-screen cut-out.
---

# AI Paglu avatar

Only the owner's face, from `face_photo` in `brand.json`, with their consent. For other real people use credited photos, never generated ones.

## Which route

| Need | Route | Cost (Dec 2026) |
|---|---|---|
| A character in any world | Flow image, Nano Banana 3 | Free on the owner's plan |
| Character that moves or says one short line | Flow video, Omni Flash, 4-6 s | About 7-15 credits a clip |
| Full-body actions to lay over a screen | Flow Veo Lite on green | Credits, quote first |
| Real face speaking the reel's audio | HeyGen, hook and CTA only | About 5-9 credits a clip |

Say the total before anything paid, and wait for yes. Prices change, so check the tool's own number.

## Picture prompt

Pass the face photo as the reference. Pattern:

> [Style] version of the man in the face photo (same face, hair, beard, skin tone), [outfit for this world], [one calm action with one prop]. [Place]. [Light]. Subject in the lower two thirds, calm empty space in the top third for a headline. No text, no watermark.

- **3D:** "soft Pixar-like render"
- **Cartoon:** "Flat 2D cartoon illustration, bold clean outlines, warm colours"
- **Comic:** "bright modern comic style with ink outlines and halftone dots"
- **Pixel:** "chunky blocky pixel-art, big flat square blocks" plus the approved pixel reference
- **To cut out:** "Full body, centred. Plain flat solid pure green background (#00FF00), evenly lit, no floor, no shadow"

Make the character once, get it approved, then pass that picture as a reference in each later scene, so the person stays the same. Finished prompts per world are in aipaglu-worlds.

Before showing it: count fingers, check hands go around props and not through them, read any text, and compare the face with the photo. Covers use a calm closed-mouth face; the owner rejected acted expressions there.

## Talking clip in Flow

> The [character] looks into the camera and says with a warm Indian-English accent: "[one short line]". His lips move clearly in sync with the words. Static locked-off camera, medium shot. Sound: only his voice, quiet room tone, no music.

Flow sometimes burns in its own subtitles. Check the frames, and patch that area from a clean frame.

## HeyGen lip-sync (in the owner's signed-in Chrome)

1. Open the approved avatar video, choose Edit as New.
2. Remove the old audio and confirm. Upload the new audio. Turn Voice Mirroring off. Add audio.
3. Rename it, say the credit cost, and Generate after a yes.
4. Download. When "Ready to post" appears, choose **Not now**.

Give HeyGen only the hook and CTA audio, not the whole reel.

## Flow trouble

| Sign | Fix |
|---|---|
| `fetch failed` on every call | The helper process died. In the flow-mcp folder run `node dist/studio.js` |
| "Not signed in" though the owner is | Close stray flow.google.com tabs in Flow's own Chrome profile |
| `no "9:16" option` or `no x1 option` | Retry with `flow_retry`, or leave the ratio out and say "Tall vertical portrait-orientation" in the prompt |
| Reference upload times out | Use `asset:<title>` for a picture already in that project |
| `EXDEV` error on Windows | Apply `tools/flow-mcp-windows.patch` from this repo, then rebuild |
