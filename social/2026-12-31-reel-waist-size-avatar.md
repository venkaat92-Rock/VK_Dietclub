# Reel: Your Belt Size Is a Health Test 📏 (AI avatar + papercut)

Script #1 from [calendar/2026-12-31-scripts-middle-age-and-parents.xlsx](../calendar/2026-12-31-scripts-middle-age-and-parents.xlsx), made into a 30 s reel in the papercut "versus" style from our [reel style analysis](../research/2026-12-31-reel-style-analysis-papercut-and-3d.md).

| File | What it is |
|---|---|
| [2026-12-31-reel-waist-size-avatar.mp4](2026-12-31-reel-waist-size-avatar.mp4) | The reel: 30 s, 1080×1920, 30 fps |
| [2026-12-31-reel-waist-size-avatar-voice.m4a](2026-12-31-reel-waist-size-avatar-voice.m4a) | The voice-over on its own |

## How it's built

| Time | Layout | On screen |
|---|---|---|
| 0–5 s | **Avatar full screen** | "Weight: normal ✓" sticker, then a papercut belt pulled tight with "BUT…" |
| 5–13 s | **Split screen** (avatar on top, papercut panel below) | "Why the waist?" ribbon, papercut man with a glowing belly, heart and glucose-meter icons, "Diabetes" and "Heart disease" tags |
| 13–20 s | **Full papercut**, avatar in a small circle | "How to check" ribbon, measuring tape, "Men < 90 cm", "Women < 80 cm", a small source line |
| 20–26 s | **Split screen** | "Remember this" cards: Weight **lies** · Fat % **tells** · Waist **warns** |
| 26–28.5 s | **Avatar full screen** | "Measure yours today" sticker and a Follow button |
| 28.5–30 s | **End card** | DietClub logo, @vkdietclub, "Simple Indian nutrition, backed by science." |

- **Captions:** a dark brown band with the key words in amber, in the same style as the reference reel.
- **Transitions:** paper-tear wipes with a paper-rip sound, plus soft pops as each element appears.
- Everything sits inside the Instagram safe zone (top 230 px and bottom 420 px kept clear).

## Production

| Step | Tool | Credits |
|---|---|---|
| Voice-over, cloned from the user's cleaned recording; pauses tightened, EQ and loudness set to -14 LUFS | Higgsfield Seed Audio | ~1.5 |
| 6 papercut graphics (paper background, scale, man, tape, heart and glucose icons, belt) | Nano Banana 3 | 3 |
| Talking avatar, 29 s at 1080p | **MAGI-2** | 72.5 |
| Editing, split screens, animation, captions, sound effects | Done here (Python + ffmpeg) | 0 |
| **Total** | | **~77** |

**Known issue:** MAGI-2's lip movements match the voice for the first ~10 s only. After that the model drifted from the reference audio, so the mouth doesn't match the words. You can see it in the split-screen and final full-screen parts. The fix is a lip-sync pass (Sync Lipsync 3) at about 88 credits for the whole clip, or less for just the second half. That needs approval before spending.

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
