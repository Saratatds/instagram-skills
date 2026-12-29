---
name: animation-styles
description: >-
  Ten named visual styles for Claude-built animations and motion graphics
  (Ukiyo-e, Risograph, Brick Toy, Data Physical, Stained Glass, Hologram HUD,
  80s Anime, Tilt-shift, Lowpoly Island, Glass Product), each with when to use
  it, palette, materials, light, camera, motion and sound. Use when the user
  asks for an animation, motion graphic, reel visual or explainer "in <style>
  style", says "use the X style", asks which style fits a post, or wants one
  idea rendered in several looks.
---

# animation-styles

Naming the style changes the whole look. "Make an animation" gets something generic; "make it Risograph"
gets a specific look. Each entry below is a full spec: apply all of it, not just the name.

## How to use

1. **Pick a style.** Use the one the user named. If they didn't name one, match the post type with the
   "Use for" lines below and suggest your top two.
2. **Build it in whatever the job needs.** HTML/CSS/SVG or Three.js for a page or loop, Remotion for a
   rendered video (see the remotion skills), or a prompt for an image/video model such as Flow (the
   `flow` MCP server). The spec is tool-agnostic.
3. **One idea, three styles.** When the user isn't sure, render the same idea in three contrasting
   styles and let them pick. That's cheap to do and shows range.
4. **Vertical by default** (1080×1920, 9:16) for reels, with the subject in the middle 60% so the
   Instagram UI doesn't cover it. Keep important text out of the top 12% and bottom 20%.
5. **Every scene sits on a stage.** The shared look across all ten is a small diorama on a plinth or
   podium in a soft studio. Keep it: it's what makes a set of styles read as one series.

---

## 01 Ukiyo-e
- **Use for:** story posts with drama, turning points, "then everything changed".
- **Look:** Japanese woodblock print. Flat colour areas, bold even black outlines, no gradients
  except a soft bokashi fade in skies and water. Visible paper grain.
- **Palette:** Prussian blue `#1F3A5F`, indigo `#2E4A7D`, vermilion `#D2462C`, ochre `#C9A34B`, washi paper `#F1E6CF`.
- **Materials and light:** a sheet of washi paper on the plinth, with the scene rising out of it in
  stacked cut layers. Even, shadowless light.
- **Camera:** a slow push-in, or a side-on parallax pan across the layers.
- **Motion:** layers rise from the paper one at a time. Waves curl in stepped, slightly jerky frames
  (12fps feel), not smooth tweening.
- **Sound:** a taiko hit on the reveal, shakuhachi breath, the rustle of paper.

## 02 Risograph
- **Use for:** quotes, bold one-line announcements, "say it loud" posts.
- **Look:** a two- or three-colour Riso print with misregistered layers (offset 2–4px), grain and
  halftone dots, and slight ink overlap where colours mix.
- **Palette:** fluoro pink `#FF48B0`, medium blue `#3255A4`, yellow `#FFE800`, on off-white `#F4F1EA`.
- **Materials and light:** a small Riso printer on the plinth rolls a poster out. Bright, flat light.
- **Camera:** static front-on, then a quick snap zoom to the poster.
- **Motion:** each colour layer prints in separately and lands slightly off-register. The type
  stamps in, with a tiny shake on impact.
- **Sound:** the printer's drum rolling, a paper slap, a stamp thud for each word.

## 03 Brick Toy
- **Use for:** step-by-step builds, "how I made X", processes in stages.
- **Look:** glossy plastic toy bricks with studs on top, bright primary colours and slightly rounded edges.
- **Palette:** red `#D01012`, yellow `#F2CD37`, blue `#0055BF`, green `#237841`, white `#F4F4F4`.
- **Materials and light:** shiny ABS plastic with crisp specular highlights. Soft key light, small
  contact shadows.
- **Camera:** a three-quarter view from above, orbiting slowly as the build grows.
- **Motion:** bricks drop in from above and snap down with a small bounce, one step per beat. Label
  each step on a small brick tile.
- **Sound:** a plastic click per brick, and a rising pitch as the build nears the end.

## 04 Data Physical
- **Use for:** stats, numbers, before/after, money posts.
- **Look:** numbers turned into real objects: stacks of coins, paper reams, blocks and jars, where
  the height of each stack is the value.
- **Palette:** brass `#B08D57`, paper white `#F7F5F0`, slate `#4A5560`, one accent green `#3FA34D` for the winner.
- **Materials and light:** metal, paper, wood. A glass cloche lifts to reveal the stacks. Museum-style
  overhead light.
- **Camera:** a low angle, so the tall stacks feel big, then a side-on pan from small to large.
- **Motion:** the stacks grow in counted steps while a number ticks up in sync. Show the scale on
  the side.
- **Sound:** coin clinks, paper thumps, and a cash-register ding on the final number.

## 05 Stained Glass
- **Use for:** emotional and festive stories, gratitude, festivals (Diwali, Christmas), tributes.
- **Look:** a gothic arch window made of jewel-toned glass panes held in dark lead lines (cames).
  It's lit from behind, so the light is the subject.
- **Palette:** ruby `#9B111E`, sapphire `#0F52BA`, emerald `#046307`, amber `#FFB000`, lead `#2B2B2B`.
- **Materials and light:** coloured glass with a strong backlight. Coloured light spills across the
  floor. Candles at the base.
- **Camera:** a slow tilt up the arch, finishing frontal and symmetrical.
- **Motion:** panes light up one by one in a story order. The light bloom pulses gently like candlelight.
- **Sound:** a choir pad or a soft bell, the crackle of candles.

## 06 Hologram HUD
- **Use for:** AI and tech explainers, "how it works", dashboards, launches of tools.
- **Look:** a cyan wireframe hologram projected above a dark pad, with readouts, scan lines, rings,
  small monospaced labels and flicker.
- **Palette:** cyan `#00E5FF`, deep navy `#020B1A`, one warning amber `#FFB020`, white for highlights.
- **Materials and light:** emissive lines only, with additive glow (bloom) and a faint grid underneath.
- **Camera:** a slow orbit around the hologram, with a push-in on whichever part is being explained.
- **Motion:** draw-on wireframes and a scan beam sweeping down. Readouts tick and labels type in.
  Use a brief glitch flicker on transitions.
- **Sound:** a synth hum, data blips and a scan whoosh.

## 07 80s Anime
- **Use for:** launches, hype intros, countdowns, "it's finally here".
- **Look:** cel-shaded 80s anime with a synthwave city, a big striped sunset sun, a retro sports car,
  speed lines and heavy film grain.
- **Palette:** magenta `#FF2A6D`, violet `#3B1C6B`, sunset yellow `#FFD319`, neon cyan `#05D9E8`, night `#1A1033`.
- **Materials and light:** flat cel colours with two-tone shadows. Neon rim light.
- **Camera:** a side-scrolling tracking shot, then a dramatic low angle for the title.
- **Motion:** a parallax skyline, the car crossing frame, and the title slamming in with speed
  lines and a chromatic flash.
- **Sound:** a gated-reverb snare and a synth arpeggio, with an engine roar on the title.

## 08 Tilt-shift
- **Use for:** city stories, day-in-the-life, travel, "a day at the office".
- **Look:** a real-world scene made to look like a tiny model, with a strong blur band top and
  bottom, boosted saturation and toy-like people and cars.
- **Palette:** natural but saturated: sky `#7EC8E3`, park green `#5DBB63`, warm roofs `#E07A5F`.
- **Materials and light:** a miniature diorama on the plinth, in bright sunny daylight with
  short shadows.
- **Camera:** high angle, about 45° down, with a slow drift across the town.
- **Motion:** traffic and people moving slightly fast (time-lapse feel). Buildings pop up as each
  part of the story arrives.
- **Sound:** a light city murmur, tiny car horns, an upbeat ukulele or glockenspiel.

## 09 Lowpoly Island
- **Use for:** journeys, roadmaps, milestones, "my 1-year plan".
- **Look:** a floating low-poly island of flat-shaded hexagon tiles in a stylised ocean, where each
  milestone is a small building or landmark.
- **Palette:** sea teal `#2EC4B6`, sand `#F4D58D`, grass `#7FB069`, rock `#8D99AE`, sky gradient `#CDEBFF`.
- **Materials and light:** faceted geometry with no textures, a soft sun and gentle ambient occlusion.
- **Camera:** an overhead orbit that follows a path from tile to tile.
- **Motion:** a path draws itself across the island. Milestones pop up with an elastic scale as the
  path reaches them, each with a flag label.
- **Sound:** light marimba notes, one per milestone, and soft waves.

## 10 Glass Product
- **Use for:** product reveals, premium launches, "introducing...".
- **Look:** a frosted and clear glass version of the product on a dark turntable between vertical
  light bars, with caustics and refraction. It reads like a luxury launch film.
- **Palette:** near-black `#0B0B0D`, glass white `#E8EEF2`, a single brand accent glow (e.g. coral `#E8825A`).
- **Materials and light:** glass with internal refraction, rim light from the vertical bars, and a
  reflective floor.
- **Camera:** a slow 360° turntable, ending on a hero three-quarter angle with a slow push-in.
- **Motion:** the light bars sweep across the glass, and the product rises out of darkness. Keep
  everything slow and weighty.
- **Sound:** a deep sub swell, a glassy shimmer and one clean chime on the reveal.

---

## Building a series
- One style per beat, with a 5–8 second mini scene each, labelled `STYLE 0N <Name>` plus a one-line "For …" use case.
- Open on the most striking style, not on number 1. Save the two most premium for last, and say so
  ("last 2 premium") to keep people watching to the end.
- End on a wide shot of every plinth together, which makes a strong final frame.
