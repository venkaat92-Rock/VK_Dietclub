# Reel: Your Belt Size Is a Health Test 📏 (AI avatar + papercut)

Script #1 from [calendar/2026-12-31-scripts-middle-age-and-parents.xlsx](../calendar/2026-12-31-scripts-middle-age-and-parents.xlsx), made into a 30 s reel in the papercut "versus" style from our [reel style analysis](../research/2026-12-31-reel-style-analysis-papercut-and-3d.md).

| File | What it is |
|---|---|
| [2026-12-31-reel-waist-size-avatar.mp4](2026-12-31-reel-waist-size-avatar.mp4) | The reel (v3): 30.5 s, 1080×1920, 30 fps, -14 LUFS |
| [2026-12-31-reel-waist-size-avatar-voice.m4a](2026-12-31-reel-waist-size-avatar-voice.m4a) | The voice-over on its own |

## How it's built (v3: expressive avatar, punchy Indian-accent voice)

**What changed in v3:**
- **Voice:** a real clone of the presenter's own voice, performed with ElevenLabs v4 (Take A: Indian-English accent, with emotion tags for punch).
- **Avatar:** rebuilt from 5 new reference photos and animated with Higgsfield Intone, which gives facial expressions and hand gestures (the MAGI-2 avatar in v1/v2 was flat).
- **Edit:** the same papercut edit, re-timed to the new voice. The avatar is face-tracked so the cut-outs line up, and the full-screen scenes keep the real hand gestures.

| Time | Avatar position | On screen |
|---|---|---|
| 0–1.7 s | **Full screen**, gesturing, zoom punch | "YOUR WEIGHT IS… **NORMAL?**" slams in over the chest, with a screen shake |
| 1.7–4.2 s | **Paper cut-out, bottom-left** | Record scratch, "BUT…", the belt shakes on "belt", ⚠️ |
| 4.2–8.4 s | **Split screen, avatar on the bottom** | "Why the waist?", a pulsing belly, "Belly fat", the scale "looks fine" ✅ |
| 8.4–13.0 s | **Cut-out, bottom-right** | "The risk": a beating heart and glucose meter, "Diabetes" and "Heart disease" tags |
| 13.0–19.9 s | **Circle picture-in-picture** that travels across the frame | The tape wraps in; "< 90 cm" and "< 80 cm" count up with a ding |
| 19.9–26.0 s | **Big cut-out, bottom-centre** | "Remember this" cards, with LIES / TELLS / WARNS stamps |
| 26.0–28.7 s | **Full screen**, pointing at the camera | "Measure yours today" 📏, Follow button with a tapping finger 👆 |
| 28.7–30.5 s | End card | DietClub logo, @vkdietclub |

- **Captions:** word-by-word, with amber highlights.
- **Transitions:** paper tear, whip-pan and flash.
- **Sound:** synthesized SFX only, no music.

## Production (v3 credits, from the Higgsfield transaction log)

| Step | Tool | Credits |
|---|---|---|
| Voice clone of the presenter (one-time, reusable for every future video) | Higgsfield voice element | 40 |
| Voice takes: 4 ElevenLabs takes + 1 Seed Audio test; Take A chosen | ElevenLabs v4 / Seed Audio 1.5 | 12.4 |
| 3 realistic avatar stills from the reference photos; kitchen still chosen | Seedream 5.5 | 3 |
| Expressive talking avatar, 29 s at 1080p | Higgsfield Intone | 188.5 |
| Face tracking, cut-out matting, editing, animation, captions, sound design | Done here (OpenCV + RVM + Python + ffmpeg) | 0 |
| **v3 total** | | **~244** |

v1/v2 (MAGI-2 + lip-sync fix, ~166 credits) stay in the git history.

## Caption (Instagram / Facebook)

> Your weight is "normal"… but what does your belt say? 📏
>
> Indians store fat around the belly even when the scale looks fine, and belly fat is the one linked to diabetes and heart disease.
>
> ✅ Measure at your belly button, breathing out normally
> 👨 Men: stay below 90 cm
> 👩 Women: stay below 80 cm
>
> Weight lies. Fat % tells. The waist warns.
>
> Measure yours today and comment your number 👇
> Follow @vkdietclub for simple Indian nutrition, backed by science.
>
> *Education only, not medical advice. AI-generated presenter.*
>
> #waistsize #bellyfat #indianhealth #diabetesawareness #hearthealth #nutritiontips #healthyindia #dietclub #weightloss #fitover40

**YouTube Shorts title:** Your belt size is a health test 📏 #shorts

**Posting checklist:**
- Tick "AI-generated / altered content" (the presenter is an AI avatar).
- Use the 0.5 s frame or a custom cover.
- Post only after approval.

## Sources
- Misra A, Chowbey P, Makkar BM et al. Consensus statement for diagnosis of obesity, abdominal obesity and the metabolic syndrome for Asian Indians. *J Assoc Physicians India* 2009;57:163–170. Source of the waist cut-offs (men ≥90 cm, women ≥80 cm, as abdominal obesity).
- ICMR-NIN, *Dietary Guidelines for Indians* (2024): abdominal obesity and its link with diabetes and heart disease.
- Live class Day 3 notes: [live-class/2026-12-11-day03-fats.md](../live-class/2026-12-11-day03-fats.md) ("Weight lies, fat % tells, the waist warns").
