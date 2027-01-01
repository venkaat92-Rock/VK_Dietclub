# Reel: Your Belt Size Is a Health Test 📏 (AI avatar + papercut)

Script #1 from [calendar/2026-12-31-scripts-middle-age-and-parents.xlsx](../calendar/2026-12-31-scripts-middle-age-and-parents.xlsx), made into a 30 s reel in the papercut "versus" style from our [reel style analysis](../research/2026-12-31-reel-style-analysis-papercut-and-3d.md).

| File | What it is |
|---|---|
| [2026-12-31-reel-waist-size-avatar.mp4](2026-12-31-reel-waist-size-avatar.mp4) | The reel: 30 s, 1080×1920, 30 fps |
| [2026-12-31-reel-waist-size-avatar-voice.m4a](2026-12-31-reel-waist-size-avatar-voice.m4a) | The voice-over on its own |

## How it's built (v2: engaging edit, lip-synced)

Your avatar changes position in almost every scene:

| Time | Avatar position | On screen |
|---|---|---|
| 0–2.4 s | **Full screen** with a zoom-in and punch | Kinetic hook "YOUR WEIGHT IS… **NORMAL?**" slams in, with a screen shake |
| 2.4–5.1 s | **Paper cut-out, bottom-left** (white sticker outline) | Record scratch, "BUT…", the papercut belt shakes on "belt", ⚠️ |
| 5.1–9.4 s | **Split screen, avatar on the bottom** | "Why the waist?", papercut man with a pulsing belly, "Belly fat", the scale "looks fine" ✅ |
| 9.4–13.4 s | **Cut-out, bottom-right** | "The risk": a beating heart and glucose meter, "Diabetes" and "Heart disease" tags |
| 13.4–19.75 s | **Circle picture-in-picture** that travels across the frame | Measuring tape wraps in; "< 90 cm" and "< 80 cm" count up with a ding; source line |
| 19.75–25.85 s | **Big cut-out, bottom-centre** | "Remember this" cards slide in, and LIES / TELLS / WARNS stamps slam down |
| 25.85–28.55 s | **Full screen** with a zoom | "Measure yours today" 📏, Follow button with a tapping finger 👆 |
| 28.55–30 s | End card | DietClub logo, @vkdietclub, tagline |

- **Captions:** word-by-word, with each highlighted word popping in amber inside a brown band. The band moves for each layout so it never covers the face.
- **Transitions:** mixed, not a single repeated wipe: paper tear, whip-pan with motion blur, and flash.
- **Sound design:** pops, paper rips, whooshes, stamp thuds, dings on the numbers, a record scratch and a riser before "Remember this". No music (music only on approval).
- **Loudness:** -13.6 LUFS, peak -1.1 dBFS. Everything sits inside the Instagram safe zone.

## Production

| Step | Tool | Credits |
|---|---|---|
| Voice-over, cloned from the user's cleaned recording; pauses tightened, EQ and loudness set to -14 LUFS | Higgsfield Seed Audio | ~2.7 |
| 6 papercut graphics | Nano Banana 3 | 3 |
| Talking avatar, 29 s at 1080p | MAGI-2 | 72.5 |
| Lip-sync fix over the full clip (the mouth now follows the voice-over) | Sync Lipsync 3 | 87.6 |
| Avatar cut-out (background matting), editing, animation, captions, sound design | Done here (RVM matting + Python + ffmpeg) | 0 |
| **Total** | | **~166** |

The first version's lip drift after 10 s is fixed: the lip-synced clip carries the voice-over exactly, and the mouth shapes were checked frame by frame.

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
