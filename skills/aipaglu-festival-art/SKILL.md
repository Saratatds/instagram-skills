---
name: aipaglu-festival-art
description: Use when making a festival, greeting or cultural post or a multi-day art series for AI Paglu, animating line art, woodcut, paper-cut or collage, or showing "Claude is drawing" in Remotion.
---

# AI Paglu festival art

A short animated artwork that draws itself, one folk style per day. Durga line art reached 761 views and Shubho Bijoya 592 (21 Dec 2026), good for this page, though festival viewers may not come back for AI content.

## Recipe

1. List the days and give each its own craft: alpana line art, woodcut, Kalighat painting, paper-cut river, torn-paper collage, realistic idol, big lettering.
2. Check each symbol, date and greeting with a reliable source, and with the owner. Religious details matter more than the animation.
3. Show the owner one still per style. Build after they choose.
4. Build in Remotion at 1080x1350 for a post or 1080x1920 for a reel, 6-10 s, 30 fps.
5. Animate in the order an artist works: sketch, outline, colour, light. End on a still, readable greeting for 2 s.
6. Put a small status pill at the top: "Claude is inking bold outlines...".

`components/` has the Remotion pieces used: `PromptBar` (typed prompt), `AISparkle` (thinking mark), `DiffusionReveal` (noise to picture) and `Spectrum`. They import `../../theme`: put `theme.example.ts` there as `theme.ts`, then set your own colours and fonts.

Drive every movement from `useCurrentFrame()`. CSS animations do not render reliably in Remotion. Remotion needs a company licence for some teams, so check remotion.dev/license.

A follow-up "how I made these" reel (5 steps, showing the posts as cards) reuses the work and brings the topic back to AI.
