# Test videos: real video with new backgrounds + AI avatar (15 s each)

Status: **Test, needs review.** Both are 1080×1920, 15 s, made from the selfie recorded on 2026-12-23.

| # | File | What it is |
|---|---|---|
| 1 | [2026-12-23-test-real-video-new-backgrounds.mp4](2026-12-23-test-real-video-new-backgrounds.mp4) | The real recording, edited: cleaned voice, pauses cut, background swapped to match what is being said |
| 1a | [2026-12-23-test-real-video-clean-voice.m4a](2026-12-23-test-real-video-clean-voice.m4a) | The cleaned voice on its own (same cut as video 1) |
| 2 | [2026-12-23-test-ai-avatar-breakfast.mp4](2026-12-23-test-ai-avatar-breakfast.mp4) | AI avatar of the same face, speaking a breakfast script in a cloned voice |

## Video 1: real video, new backgrounds

**What was done**
- **Voice:** voice isolated from room noise (Higgsfield stem separation, htdemucs), then EQ, de-noise, compression and loudness set to about -15 LUFS for social. Background noise dropped from about 14 dB below the voice to about 35 dB below.
- **Edit:** 22.7 s trimmed to 15 s by cutting the pauses (jump cuts), with punch-in zooms on alternate cuts so the jumps feel intentional. "Thank you" at the end was cut for time.
- **Background swap:** the person is cut out frame by frame (Robust Video Matting), and placed on AI-generated backgrounds (Higgsfield, nano_banana_3) with depth blur, colour matching and light wrap:
  - 0–4.3 s "nutrition enthusiast…": nutrition studio with shelves of grains and plants
  - 4.3–8.6 s "the food that we eat… best food": Indian kitchen with fruit, dal, eggs, paneer
  - 8.6–15 s "valuable insights… follow this page": outside a modern office building at golden hour
- **Mirror fixed:** the front camera had flipped the video (shirt text was backwards); it is un-mirrored.
- **Graphics:** word-by-word captions (key words in amber), @vkdietclub pill top-left, animated "+ FOLLOW DIETCLUB" button in the last 1.3 s.

**Spoken script (as recorded)**
> So I am your nutrition enthusiast. I am going to post a video regarding the food that we eat and what is the best food that we can eat. If you need some valuable insights about the nutrition around us, please do follow this page.

**Known limits**
- The source is 624×1112, so the face is upscaled and a little soft. Recording in 1080p or 4K on the back camera will make the biggest difference.
- Hair edges are good; fast head turns get some motion blur from the original recording.

## Video 2: AI avatar, breakfast benefits

**What was done**
- **Avatar still:** one frame of the selfie, edited (Higgsfield Seedream 5.5) to a plain olive t-shirt in a bright kitchen, keeping the face.
- **Voice:** cloned from the cleaned recording (Higgsfield Seed Audio 1.0).
- **Video:** Higgsfield Intone talking-head model, 720p (105 credits), upscaled to 1080×1920 with captions, @vkdietclub pill, "AI avatar" label and Follow button.

**Script**
> Don't skip breakfast! A protein-rich breakfast keeps you full longer, cuts mid-morning cravings, and gives you steady energy. Try besan chilla, eggs or paneer bhurji. Follow DietClub for more!

**Evidence for the claims**
- Higher-protein breakfasts increase fullness and reduce later snacking: Leidy HJ et al. *Am J Clin Nutr* 2013;97(4):677–688.
- Protein is the most satiating macronutrient: Westerterp-Plantenga MS et al. *Annu Rev Nutr* 2009;29:21–41.
- Protein amounts for besan chilla, eggs and paneer bhurji: see [2026-12-21-reel-protein-breakfasts.md](2026-12-21-reel-protein-breakfasts.md).

**Posting rule:** tick "AI-generated / altered content" on Instagram, Facebook and YouTube for video 2 (the face and voice are AI). Video 1 changes only the background, but tick the label for it too to be safe.

## Credits used (Higgsfield)
| Item | Credits |
|---|---|
| 3 backgrounds + avatar still | about 3 |
| Cloned voice (2 takes) | 3 |
| Intone avatar video, 720p 15 s | 105 |
| **Total** | **about 111** |

Not medical advice: general nutrition education only.

Source scripts: [video-src/2026-12-23-test-videos/](video-src/2026-12-23-test-videos/)
