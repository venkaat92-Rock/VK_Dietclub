# Working in this repo

This repo holds nutrition content for VK Dietclub (not code).

- Commit and push each finished piece of content as soon as it is created, so the repo stays up to date in real time.
- Keep the three areas separate: book study notes in `nutrition-book/`, live class notes in `live-class/`, and content creation in `blog/`, `social/`, `newsletters/`, `handouts/`, `research/`, `calendar/`. In CONTENT_INDEX.md use the Type `Nutrition book`, `Live class`, or the content type (Blog, Social, ...).
- Put each piece in the matching folder (see README.md) and name it `YYYY-MM-DD-short-topic.md`.
- Add a row for every new piece to the top of the table in CONTENT_INDEX.md in the same commit.
- Keep claims evidence-based; put sources at the bottom of the piece or in `research/`.
- Avoid diagnosing or prescribing; add a short "not medical advice" note to health-condition content.

## Voice cleanup for every uploaded video or audio

Do this first, before any editing, whenever a recording is uploaded:

1. Isolate the voice with Higgsfield `separate_stems` (mode `two`, keep `vocals`). It is free (0 credits). Upload the file with `media_upload` + curl PUT + `media_confirm`, then curl it into the Higgsfield sandbox and run the separation there.
2. Polish the isolated voice with ffmpeg:
   `highpass=f=80,lowpass=f=14000,afftdn=nr=12:nf=-45,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.0:g=3,equalizer=f=7000:t=q:w=2:g=-2,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=4,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5:LRA=7`
3. Check it: compare the noise level in a pause before and after (`volumedetect` on a silent stretch), and say the numbers to the user.
4. Keep the cleaned voice as its own file next to the video (`...-clean-voice.m4a`), and use it as the video's audio.
