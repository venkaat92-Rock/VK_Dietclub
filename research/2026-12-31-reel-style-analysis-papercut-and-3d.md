# Reel Style Analysis: Papercut "Versus" and 3D Explainer

Two Tamil reels the user shared on 2026-12-31, studied for **style only** (not their content). The aim is to borrow the *format* for DietClub, not their assets, characters or branding.

| | Reel 1 | Reel 2 |
|---|---|---|
| Page | Theni Live ("Map Story Tamil") | Sandy 3D Stories |
| Topic | Chennai vs Bangalore | Proposed 92 km sea bridge, Chennai |
| Length | 66 s, 1080×1920, 30 fps | 93 s, 1080×1920 |
| Views when checked | ~54k (title says 87k), 898 reactions, 1 day old | ~68k, 2 days old |
| Look | Flat **papercut / craft-paper** infographic | Stylised **3D city model** with a glowing "hologram" bridge |
| Voice | Tamil narrator throughout, captions match the words | Tamil narrator throughout, captions in English |

---

## Reel 1: Papercut "versus" style

**What you see**
- **The same split screen every time.** The left half is beige for Bangalore and the right half is mint for Chennai, divided by a torn-paper edge. The viewer learns the layout once and then just watches the numbers change.
- **Craft textures.** The background is kraft paper. Labels are tag-style stickers (maroon or teal), and the cut-outs have a soft drop shadow, like paper on a table.
- **A header ribbon** names each section ("Population", "Language", "Heat", "Metro ticket", "Tech jobs", "Verdict"). There are 10 sections in 66 s, so roughly one every 5–6 s.
- **Fun charts made of objects:**
  - People icons for population.
  - A 100-square grid for "80 of 100 speak Tamil".
  - Smiling sun and thermometers for heat.
  - Ticket stubs for fares.
  - A toy bus and train.
  - Building blocks for jobs.
- **Reveal rhythm:** each section shows Chennai's number first, then Bangalore's. Every 2–3 s something new pops in, so there's always a small "wait for it".
- **Caption band:** a dark brown strip in the lower third with 1–2 short lines. The key word is coloured amber.
- **Transitions:**
  - A **paper-tear wipe** after the intro, at about 13 s.
  - A one-frame solid red flash between sections.
  - Otherwise, elements simply pop in place.
- **Tiny source line** under each header ("Census 2011", "UN World Urbanization Prospects 2025"). It builds trust without clutter.
- **Ending:**
  - A verdict card ("Cheaper: Chennai · More jobs: Bangalore").
  - Then a question sticker: "Which city are you from?"
  - Then a brand card ("Map Story Tamil · @theni.live · Follow").

**Why it works**
1. One fixed comparison layout keeps the brain relaxed and focused on the numbers.
2. Each section is a mini cliff-hanger: it shows one side, then the other.
3. The handmade, warm look stands out from glossy stock footage in the feed.
4. It ends with an easy, personal question, which drives lots of comments.

---

## Reel 2: 3D explainer style

**What you see**
- **A miniature 3D world:** low-detail buildings, toy-like people, a lighthouse, and soft daylight.
- **Colour language:**
  - **Glowing cyan glass** = the proposed or "good" thing (the bridge, the piers).
  - **Red overlay** = the problem (blocked land, storm surge, risk).
  - The viewer reads good vs bad before reading a word.
- **Shots:** 15 cuts in 93 s, about one every 6 s. Each shot is a **slow camera move** (fly-over, push-in, or a cut-away into the ground under the sea to show piers in rock layers).
- **Explainer close-ups:** a human foot with sand slipping ("ever felt the sand slip under your feet?"). An everyday feeling explains the science.
- **Info chip** in the top-left: a small dark card with a tiny label and one italic line ("STUDY STAGE · IIT Madras", "TODAY · Proposed only"). It acts like a news ticker.
- **Captions:** 2–3 lines in the lower third, white bold sans-serif, with the key word in **yellow**, and no box behind them.
- **Story arc:**
  1. Question hook ("A bridge over Marina's sea?").
  2. Why.
  3. Problem 1, then problem 2.
  4. "Problem solved? No!"
  5. Cost.
  6. Status.
  7. Comment question ("Would you drive on it?").
- **Honesty line** in the description: "3D design shown is an artist's impression." That's good practice for AI visuals.

**Why it works**
1. It opens with a curious question, not a statement.
2. "Problem solved? No!" twists keep people watching to the end.
3. Colour coding makes complex engineering understandable in a glance.
4. Everyday comparisons (sand under your feet) make science feel personal.

---

## How to use these styles for DietClub

| Our format | Borrowed from | DietClub topics that fit (from our 32 scripts) |
|---|---|---|
| **Papercut "Versus"** | Reel 1 | Amla vs Orange (vitamin C) · Ragi vs Milk (calcium) · Home tiffin vs Packaged tiffin (sugar) · Global BMI vs Indian BMI · Fresh oil vs Reused oil · Plate at 25 vs Plate at 45 |
| **3D "Inside the body"** | Reel 2 | Chai blocking iron · Calcium leaving bones after 40 · Sugar spike with a carb alone vs with dal · Melatonin and phone light · What reheated oil does |

**Our style rules (DietClub version, not a copy):**
- **Papercut look:** cream paper (#fdf8ee) and deep green (#0d3b2c) halves. Amber (#f4a83a) for the key word, and green tag stickers.
- **Food as charts:**
  - Teaspoon icons for sugar, salt and oil (1 icon = 1 tsp).
  - A 100-person grid ("70 of 100 Indians are low in vitamin D").
  - A "sugar thermometer" instead of a heat thermometer.
- **3D look:**
  - **Green glow = good for you** and **red overlay = risk**, the same colour language as Reel 2 but in our colours.
  - Keep "AI-generated visuals" in the caption.
- **Same reveal rhythm:** a new element every 2–3 s and one section every 5–6 s.
- **Ending:** end on a personal question ("Which one is on your plate today?"), then a DietClub follow card.
- **Small source line** under each header (ICMR-NIN, WHO), the way Reel 1 shows its census source.
- Keep text out of the top 230 px and bottom 420 px (Instagram safe zone). Both reels sit just inside it.

**Rough production cost (Higgsfield credits, estimates):**

| Style | How we'd make it | Credits per reel |
|---|---|---|
| Papercut Versus (30–45 s) | 10–15 paper-cut images with nano_banana (0.75 each), animated here with Python/ffmpeg (pop-ins, count-ups, tear wipes), cloned voice (~1.5) | ~10–15 |
| 3D Explainer (45–60 s) | 6–8 animated 3D shots with a video model (Wan 2.7 ≈ 22.5 per 15 s; better models cost more), plus voice | ~100–250 |

The papercut style is the cheapest way to look "premium" and suits our comparison-heavy nutrition facts.

## Analysis method
- I downloaded both reels with yt-dlp in the Higgsfield sandbox.
- I found the scene cuts with ffmpeg scene detection. Reel 1 cuts at 7.0, 13.1, 29.5, 35.3, 46.0, 51.3, 62.2 s. Reel 2 cuts at 8.5, 11.6, 15.3, 18.0, 21.6, 26.7, 33.0, 36.5, 50.1, 54.3, 59.4, 61.9, 74.3, 85.3, 88.8 s.
- I made contact sheets every 2–4 s.
- I transcribed both with Whisper (Tamil).
- The files were used for analysis only, not reposted.
