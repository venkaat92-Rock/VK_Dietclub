"""Reel v2: 'Your belt size is a health test' - engaging edit.
Avatar changes position scene to scene: full screen -> paper cut-out bottom-left -> split (avatar below)
-> cut-out bottom-right on green -> circle PiP -> big cut-out bottom-centre -> full screen -> end card.
Kinetic word-by-word captions, zoom punches, screen shake, counters, stamps, varied transitions, richer SFX.
usage: reel2.py out.mp4 [--preview t1,t2,...]"""
import sys, subprocess, wave, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.path.insert(0, '/tmp/claude-0/s/885751222130/scratchpad/r1/work')
import reel as R
from reel import (W, H, G, ease, back, sticker, ribbon, shadowed, fit, place, popped, torn_edge_profile,
                  AMBER, DEEP, CREAM, GREEN, BROWN, MAROON, TEAL, A_SCALE, A_MAN, A_TAPE, A_ICONS, A_BELT,
                  PAPER_FULL, LOGO_S, LOGO_L, fPill, fLab, fSmall, fBtn, fEnd, fEndS, FD)

FPS, TOTAL = 30, 30.5
AV = G + 'avatar_in.mp4'
ALPHA = G + 'alpha_in.mkv'
VOICE = G + 'voiceIN_final.wav'
FONT = lambda n, s: ImageFont.truetype(FD + n, s)
fCapW, fHook1, fHook2, fNum, fCardW, fStamp, fRibS = (FONT('InterDisplay-Black.otf', 62), FONT('InterDisplay-Black.otf', 70),
    FONT('InterDisplay-Black.otf', 150), FONT('InterDisplay-Black.otf', 92), FONT('InterDisplay-Black.otf', 72),
    FONT('InterDisplay-Black.otf', 66), FONT('InterDisplay-Black.otf', 46))
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
FACE_Y = 809
TRK = np.load(G + 'track_in.npy')
def trk(t):
    j = int(np.clip(round(t * 30), 0, TRK.shape[1] - 1)); return TRK[1, j], TRK[2, j], TRK[3, j]
def norm(img, t, alpha=False):
    # move/scale the avatar so the face sits where the layouts expect it (cx 556, cy 809, width ~635)
    cx, cy, w = trk(t); sc = float(np.clip(635 / w, 0.9, 1.45))
    M = np.float32([[sc, 0, 556 - sc * cx], [0, sc, FACE_Y - sc * cy]])
    if alpha: return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
CREAM_BG = PAPER_FULL.crop((0, 0, W, int(H * 0.5))).resize((W, H), Image.LANCZOS)
GREEN_BG = R.END_BG
CUTR_BG = PAPER_FULL.transpose(Image.FLIP_TOP_BOTTOM)

# word timings from the voice (whisper), used for kinetic captions
WORDS = [(0.0, 'Your'), (0.36, 'weight'), (0.62, 'is'), (0.84, '*normal?*'), (1.14, 'But'), (1.7, 'your'), (1.84, '*belt*'), (2.22, 'is'), (2.48, 'telling'), (2.68, 'a'), (2.84, 'very'), (3.18, '*different*'), (3.46, 'story'), (4.4, 'We'), (4.64, 'Indians'), (4.98, 'store'), (5.28, 'fat'), (5.56, 'around'), (5.88, 'the'), (6.06, '*belly*'), (6.34, 'even'), (7.12, 'when'), (7.34, 'the'), (7.48, '*scale*'), (7.76, 'looks'), (8.06, 'fine'), (8.42, 'And'), (9.1, 'that'), (9.24, 'belly'), (9.5, 'fat?'), (9.82, "It's"), (10.36, 'linked'), (10.52, 'to'), (10.7, '*diabetes*'), (11.02, 'and'), (11.8, '*heart*'), (12.06, '*disease*'), (13.08, 'So'), (13.26, 'grab'), (13.5, 'a'), (13.64, '*tape*'), (14.24, 'Measure'), (14.58, 'at'), (14.9, 'your'), (15.04, '*belly*'), (15.26, '*button*'), (16.06, 'Men:'), (16.34, 'stay'), (16.76, 'below'), (17.02, '*90*'), (17.42, '*cm*'), (18.48, 'Women:'), (18.68, 'below'), (19.1, '*80*'), (19.4, '*cm*'), (20.12, 'Remember'), (20.46, 'this…'), (21.26, '*Weight*'), (21.58, 'lies'), (22.46, '*Fat*'), (22.74, '*%*'), (23.32, 'tells'), (23.7, 'and'), (24.38, 'your'), (24.52, '*waist*'), (24.92, 'warns'), (26.06, 'Measure'), (26.4, 'yours'), (26.66, '*today*'), (27.04, 'and'), (27.56, 'follow'), (27.84, '*DietClub*')]
STARTS = [0.0, 1.14, 2.22, 4.4, 6.34, 8.42, 10.7, 13.08, 14.24, 16.06, 18.48, 20.12, 21.26, 22.46, 23.7, 26.06, 27.04]
BREAKS = [[w[0] for w in WORDS].index(x) for x in STARTS] + [len(WORDS)]
CHUNKS = [(WORDS[BREAKS[i]][0], WORDS[BREAKS[i]:BREAKS[i + 1]]) for i in range(len(BREAKS) - 1)]
CAP_END = 28.68

SC = [(0.0, 'hook'), (1.68, 'cutL'), (4.25, 'splitR'), (8.42, 'cutR'), (12.96, 'paper'), (19.94, 'cards'), (25.99, 'cta'), (28.68, 'end')]
TRANS = {1.68: 'tear', 4.25: 'whip', 8.42: 'tear', 12.96: 'whip', 19.94: 'tear', 25.99: 'flash', 28.68: 'tear'}
TR = 0.34
CAP_Y = {'hook': 1405, 'cutL': 1405, 'splitR': 905, 'cutR': 1405, 'paper': 1430, 'cards': 820, 'cta': 1405, 'end': None}


def scene_at(t):
    cur = SC[0]
    for s in SC:
        if t >= s[0]: cur = s
    return cur


def emoji(ch, size):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((8, 4), ch, font=EMO, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)


E_WARN, E_TAPE, E_POINT, E_CHECK = emoji('\u26a0\ufe0f', 110), emoji('\U0001F4CF', 110), emoji('\U0001F446', 120), emoji('\u2705', 90)

# ---------- static pieces ----------
S_BUT = sticker("BUT\u2026", MAROON, font=fNum, angle=6, pad=(40, 14))
S_BELLY = sticker("BELLY FAT", AMBER, fg=DEEP, angle=-5)
S_FINE = sticker("\u201clooks fine\u201d", CREAM, fg=DEEP, font=R.fTagS, angle=4, pad=(22, 10))
S_DIAB = sticker("DIABETES", MAROON, font=fRibS, angle=-4)
S_HEART = sticker("HEART DISEASE", MAROON, font=fRibS, angle=3)
S_HOW = sticker("belly button \u00b7 breathe out", CREAM, fg=DEEP, font=R.fTagS, angle=0, pad=(24, 10), border=False)
S_TODAY = sticker("MEASURE YOURS TODAY", AMBER, fg=DEEP, font=fBtn, angle=-3, pad=(36, 18))
R_WHY, R_RISK, R_HOW, R_REM = ribbon("WHY THE WAIST?"), ribbon("THE RISK", fill=MAROON), ribbon("HOW TO CHECK", fill=MAROON), ribbon("REMEMBER THIS")
BIG_BELT = fit(A_BELT, w=620); BIG_MAN = fit(A_MAN, h=520); BIG_TAPE = fit(A_TAPE, w=640); SCALE_S = fit(A_SCALE, h=200)
def _strict(im):
    a = np.asarray(im).copy(); al = a[..., 3].astype(np.float32)
    a[..., 3] = (np.clip((al - 90) / 110, 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')
HEART_ICON = fit(_strict(R.cutout(G + 'icons.png')), w=560)


def card(word, colw):
    w, h = 900, 140
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=24, fill=(255, 252, 244, 255), outline=(222, 210, 186, 255), width=3)
    d.text((44, 28), word, font=fCardW, fill=DEEP)
    return shadowed(ImageOps.expand(im, border=14, fill=(0, 0, 0, 0)), 9, 0.3, (0, 6))


CARDS = [(card("Weight", MAROON), sticker("LIES", MAROON, font=fStamp, angle=-6, pad=(26, 8)), 21.26, 21.58, -1),
         (card("Fat %", TEAL), sticker("TELLS", TEAL, font=fStamp, angle=-6, pad=(26, 8)), 22.46, 23.32, 1),
         (card("Waist", AMBER), sticker("WARNS", AMBER, fg=DEEP, font=fStamp, angle=-6, pad=(26, 8)), 24.52, 24.92, -1)]


# ---------- avatar helpers ----------
def zoom_crop(fr, z, cy=FACE_Y):
    if abs(z - 1) < 1e-3: return fr
    w, h = int(W / z), int(H / z); x0 = (W - w) // 2
    y0 = int(np.clip(cy - h * cy / H, 0, H - h))
    return cv2.resize(fr[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_LINEAR)


def cutout_layer(fr, al, scale, cx, face_y):
    """paper-sticker cut-out of the avatar: alpha matte + white outline + soft shadow, placed so face centre lands at (cx, face_y)"""
    s = scale; sw, sh = int(W * s), int(H * s)
    rgb = cv2.resize(fr, (sw, sh), interpolation=cv2.INTER_AREA)
    a = cv2.resize(al, (sw, sh), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    a = np.clip((a - 0.30) / 0.55, 0, 1)
    fx = np.clip(np.minimum(np.arange(sw), sw - 1 - np.arange(sw)) / (260 * s), 0, 1) ** 1.5
    ys = np.arange(sh) / s
    fy = np.clip((FACE_Y + 1080 - ys) / 520, 0, 1) ** 1.2
    a = a * fx[None, :] * fy[:, None]
    ab = (a > 0.5).astype(np.uint8)
    edge_fade = (fx[None, :] * fy[:, None]).astype(np.float32)
    outline = cv2.dilate(ab, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))).astype(np.float32)
    outline = cv2.GaussianBlur(outline, (5, 5), 0) * edge_fade
    shadow = cv2.GaussianBlur(outline, (0, 0), 14) * 0.45
    ox, oy = int(cx - W / 2 * s), int(face_y - FACE_Y * s)
    canvas = np.zeros((H, W, 4), np.float32)
    def blit(img4, dx, dy):
        x0, y0 = max(0, ox + dx), max(0, oy + dy); x1, y1 = min(W, ox + dx + sw), min(H, oy + dy + sh)
        if x1 <= x0 or y1 <= y0: return
        src = img4[y0 - oy - dy:y1 - oy - dy, x0 - ox - dx:x1 - ox - dx]
        dst = canvas[y0:y1, x0:x1]; aa = src[..., 3:4]
        dst[..., :3] = src[..., :3] * aa + dst[..., :3] * (1 - aa); dst[..., 3:4] = aa + dst[..., 3:4] * (1 - aa)
    blit(np.dstack([np.zeros((sh, sw, 3), np.float32), shadow]), 0, 10)
    blit(np.dstack([np.full((sh, sw, 3), 253, np.float32), outline]), 0, 0)
    blit(np.dstack([rgb.astype(np.float32), a]), 0, 0)
    canvas[..., 3] *= 255
    return Image.fromarray(canvas.clip(0, 255).astype(np.uint8), 'RGBA')


def panel_crop(fr, ph, z=1.05):
    w, h = int(W / z), int(ph / z); x0 = (W - w) // 2
    y0 = int(np.clip(FACE_Y - h * 0.46, 0, H - h))
    return Image.fromarray(cv2.resize(fr[y0:y0 + h, x0:x0 + w], (W, ph), interpolation=cv2.INTER_LINEAR))


def circle_pip(fr, d):
    s = 620; x0 = (W - s) // 2; y0 = int(np.clip(FACE_Y - s * 0.45, 0, H - s))
    c = Image.fromarray(cv2.resize(fr[y0:y0 + s, x0:x0 + s], (d, d), interpolation=cv2.INTER_AREA)).convert('RGBA')
    m = Image.new('L', (d, d), 0); ImageDraw.Draw(m).ellipse((0, 0, d - 1, d - 1), fill=255); c.putalpha(m)
    ring = Image.new('RGBA', (d + 20, d + 20), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, d + 19, d + 19), fill=(255, 253, 246, 255))
    ring.alpha_composite(c, (10, 10)); return shadowed(ImageOps.expand(ring, border=16, fill=(0, 0, 0, 0)), 10, 0.4, (0, 6))


EDGE = torn_edge_profile(11)


def torn_join(L, y0, flip=False):
    d = ImageDraw.Draw(L); off = -6 if not flip else 6
    pts = [(x, y0 + EDGE[x] + off) for x in range(0, W, 6)] + [(W, y0 + EDGE[-1] + off)]
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon(pts + [(W, y0 + (40 if not flip else -40)), (0, y0 + (40 if not flip else -40))], fill=(0, 0, 0, 90))
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.polygon(pts + [(W, y0 + (36 if not flip else -36)), (0, y0 + (36 if not flip else -36))], fill=(255, 254, 249, 255))


def bob(t, amp=6, sp=2.2, ph=0.0):
    return amp * np.sin(t * sp + ph)


def slam(im, t, t0, dur=0.22):
    """stamp effect: big -> normal with slight overshoot"""
    if t < t0: return None
    x = min(1, (t - t0) / dur); s = 1.9 - 0.9 * ease(x)
    if x >= 1: s = 1 + 0.04 * np.exp(-(t - t0 - dur) * 10) * np.sin((t - t0 - dur) * 40)
    im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if x < 0.4: im2.putalpha(im2.split()[3].point(lambda v: int(v * x / 0.4)))
    return im2


def slide_in(L, im, cx, cy, t0, t, frm=-1, dur=0.35):
    if t < t0: return
    k = back((t - t0) / dur); x = cx + frm * (1 - k) * (W * 0.9)
    L.alpha_composite(im, (int(x - im.width / 2), int(cy - im.height / 2)))


def counter(L, t, t0, val, unit, cx, cy, fill, fg):
    if t < t0: return
    k = ease((t - t0) / 0.5); v = int(round(val * k))
    st = sticker(f"< {v} {unit}", fill, fg=fg, font=fNum, angle=-3 if fill == TEAL else 2, pad=(40, 12))
    place(L, st, cx, cy, t0, t, 0.3)


# ---------- scenes ----------
def hook_zoom(t):
    z = 1.20 - 0.20 * ease(t / 0.55)
    if t >= 0.84: z += 0.10 * ease((t - 0.84) / 0.18)
    return z


def render(name, fr, al, t):
    if name not in ('hook', 'cta', 'end'): fr, al = norm(fr, t), norm(al, t, True)
    if name == 'hook':
        L = Image.fromarray(zoom_crop(fr, hook_zoom(t), trk(t)[1])).convert('RGBA'); d = ImageDraw.Draw(L)
        # kinetic hook title
        a1 = ease((t - 0.05) / 0.25)
        if a1 > 0:
            tx = "YOUR WEIGHT IS"; tw = fHook1.getlength(tx)
            d.text(((W - tw) / 2, 985 + (1 - a1) * 30), tx, font=fHook1, fill=(255, 255, 255, int(255 * a1)), stroke_width=7, stroke_fill=(12, 30, 22, int(230 * a1)))
        if t >= 0.84:
            big = Image.new('RGBA', (900, 200), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
            tx = "NORMAL?"; tw = fHook2.getlength(tx); bd.text(((900 - tw) / 2, 10), tx, font=fHook2, fill=AMBER, stroke_width=9, stroke_fill=(12, 30, 22))
            im = slam(big, t, 0.84)
            if im: L.alpha_composite(im, ((W - im.width) // 2, 1165 - im.height // 2))
        return L
    if name == 'cutL':
        L = CREAM_BG.convert('RGBA').copy()
        place(L, fit(R_RISK, w=520), 300, 330, 1.69, t)
        # belt big top-right, shakes on 'belt'
        if t >= 1.70:
            jit = (np.random.default_rng(int(t * 60)).normal(0, 9, 2) if 1.84 <= t < 2.18 else (0, 0))
            bi = popped(BIG_BELT, back((t - 1.70) / 0.35))
            L.alpha_composite(bi, (int(720 - bi.width / 2 + jit[0]), int(640 - bi.height / 2 + jit[1] + bob(t, 4))))
        place(L, S_BUT, 760, 900, 1.70, t)
        place(L, E_WARN, 930, 440, 1.90, t)
        L.alpha_composite(cutout_layer(fr, al, 0.80, 330, 1130 + bob(t, 3, 1.3)))
        return L
    if name == 'splitR':
        PH = 1000
        L = CREAM_BG.convert('RGBA').copy()
        L.paste(panel_crop(fr, H - PH), (0, PH))
        torn_join(L, PH, flip=True)
        place(L, R_WHY, 540, 330, 4.32, t)
        if t >= 4.64:
            pulse = 1 + (0.05 * np.sin((t - 6.06) * 9) if t >= 6.06 else 0)
            m = popped(BIG_MAN, back((t - 4.64) / 0.4) * pulse)
            L.alpha_composite(m, (int(330 - m.width / 2), int(660 - m.height / 2 + bob(t, 4))))
        place(L, S_BELLY, 440, 600, 6.06, t)
        place(L, SCALE_S, 800, 560, 7.48, t)
        place(L, S_FINE, 800, 700, 7.76, t)
        if t >= 8.06: place(L, E_CHECK, 900, 470, 8.06, t)
        return L
    if name == 'cutR':
        L = CUTR_BG.convert('RGBA').copy()
        place(L, R_RISK, 540, 330, 8.48, t)
        if t >= 9.24:
            beat = 1 + 0.05 * max(0, np.sin((t - 9.24) * 7.5)) ** 8
            ic = popped(HEART_ICON, back((t - 9.24) / 0.35) * beat)
            L.alpha_composite(ic, (int(330 - ic.width / 2 + 60), int(620 - ic.height / 2)))
        place(L, S_DIAB, 250, 880, 10.70, t)
        place(L, S_HEART, 330, 1010, 11.80, t)
        L.alpha_composite(cutout_layer(fr, al, 0.78, 830, 1180 + bob(t, 3, 1.3, 1)))
        return L
    if name == 'paper':
        kb = 1 + 0.035 * ease((t - 12.96) / 6.98)
        base = PAPER_FULL.convert('RGBA')
        if kb > 1.001:
            w, h = int(W / kb), int(H / kb); base = base.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h)).resize((W, H), Image.LANCZOS)
        L = base.copy(); d = ImageDraw.Draw(L)
        place(L, R_HOW, 540, 335, 13.02, t)
        src = "Cut-offs: Indian consensus guidelines (Misra et al., 2009)"; sw = fSmall.getlength(src)
        d.text(((W - sw) / 2, 400), src, font=fSmall, fill=(110, 90, 70, int(255 * ease((t - 13.18) / 0.4))))
        if t >= 13.29:  # tape 'wraps' in: grows from the centre horizontally
            k = back((t - 13.29) / 0.45); tp = BIG_TAPE.resize((max(1, int(BIG_TAPE.width * max(0.02, k))), BIG_TAPE.height), Image.LANCZOS)
            L.alpha_composite(tp, (int(640 - tp.width / 2), int(760 - tp.height / 2 + bob(t, 3))))
        place(L, E_TAPE, 930, 520, 13.64, t)
        # avatar PiP travels: top-left, then drops beside the numbers
        d0 = 300; px, py = 190, 640
        if t >= 15.89: k = ease((t - 15.89) / 0.4); px, py = 190 + (880 - 190) * k, 640 + (1270 - 640) * k; d0 = int(300 - 80 * k)
        place(L, circle_pip(fr, d0), px, py, 13.08, t)
        place(L, S_HOW, 580, 1105, 14.24, t)
        counter(L, t, 16.06, 90, "cm", 480, 1215, TEAL, (255, 255, 255))
        place(L, sticker("MEN", TEAL, font=fRibS, angle=-4, pad=(20, 6)), 150, 1150, 16.06, t)
        counter(L, t, 18.48, 80, "cm", 480, 1335, AMBER, DEEP)
        place(L, sticker("WOMEN", AMBER, fg=DEEP, font=fRibS, angle=3, pad=(20, 6)), 150, 1290, 18.48, t)
        return L
    if name == 'cards':
        L = CREAM_BG.convert('RGBA').copy()
        place(L, R_REM, 540, 300, 19.8, t)
        for i, (c, stp, t0, t1, frm) in enumerate(CARDS):
            y = 440 + i * 128
            slide_in(L, c, 540, y, t0, t, frm)
            im = slam(stp, t, t1)
            if im: L.alpha_composite(im, (int(800 - im.width / 2), int(y - im.height / 2)))
        L.alpha_composite(cutout_layer(fr, al, 0.84, 540, 1360 + bob(t, 3, 1.2)))
        return L
    if name == 'cta':
        z = 1.14 - 0.14 * ease((t - 25.99) / 0.45)
        if t >= 27.56: z += 0.06 * ease((t - 27.56) / 0.3)
        L = Image.fromarray(zoom_crop(fr, z, trk(t)[1])).convert('RGBA')
        place(L, S_TODAY, 540, 1150, 26.06, t)
        place(L, E_TAPE, 880, 1040, 26.66, t)
        if t >= 27.56:
            k = back((t - 27.56) / 0.35); bw, bh = 560, 108
            btn = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
            bd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=54, fill=DEEP)
            tx = "+  FOLLOW DIETCLUB"; tw = bd.textlength(tx, font=fBtn); bd.text(((bw - tw) / 2, 26), tx, font=fBtn, fill=CREAM)
            p = max(0.05, k) * ((1 + 0.04 * np.sin((t - 27.92) * 9)) if t > 27.92 else 1)
            btn = shadowed(ImageOps.expand(btn.resize((max(1, int(bw * p)), max(1, int(bh * p))), Image.LANCZOS), border=14, fill=(0, 0, 0, 0)))
            L.alpha_composite(btn, ((W - btn.width) // 2, 1275 - btn.height // 2))
            if t >= 27.8:  # tapping finger
                tap = 14 * abs(np.sin((t - 27.8) * 7)); L.alpha_composite(E_POINT, (720, int(1300 + tap)))
        return L
    if name == 'end':
        L = GREEN_BG.convert('RGBA').copy(); d = ImageDraw.Draw(L)
        lg = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(lg).ellipse((0, 0, 299, 299), fill=CREAM + (255,)); lg.alpha_composite(LOGO_L, (20, 20))
        place(L, shadowed(lg, 12, 0.4), 540, 700 + bob(t, 5), 28.73, t, 0.4)
        place(L, ribbon("DietClub", fill=AMBER, fg=DEEP, font=fEnd), 540, 960, 28.88, t)
        place(L, sticker("@vkdietclub  \u00b7  FOLLOW", CREAM, fg=DEEP, font=fBtn, angle=-2), 540, 1110, 29.03, t)
        a = int(255 * ease((t - 29.23) / 0.4))
        for i, ln in enumerate(["Simple Indian nutrition,", "backed by science."]):
            tw = fEndS.getlength(ln); d.text(((W - tw) / 2, 1230 + i * 52), ln, font=fEndS, fill=CREAM + (a,))
        return L


def captions(L, t, name):
    y0 = CAP_Y[name]
    if y0 is None or t >= CAP_END: return
    cur = None
    for i, (s, ws) in enumerate(CHUNKS):
        if t >= s: cur = (s, ws)
    if not cur: return
    s, ws = cur
    toks = [(wt, w.strip('*'), w.startswith('*')) for wt, w in ws]
    sp = 18; widths = [fCapW.getlength(w) for _, w, _ in toks]
    bw = int(sum(widths) + sp * (len(toks) - 1) + 64); bh = 100
    k = ease((t - s) / 0.12)
    band = Image.new('RGBA', (bw + 40, bh + 40), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.rounded_rectangle((20, 20, bw + 19, bh + 19), radius=18, fill=BROWN + (int(240 * k),))
    x = 52
    for (wt, w, hi), ww in zip(toks, widths):
        act = t >= wt; age = t - wt
        col = (AMBER if hi else (255, 250, 240)) if act else (200, 185, 165)
        a = 255 if act else 150
        lift = int(8 * (1 - ease(age / 0.12))) if act and age < 0.12 else 0
        if act and hi and age < 0.25:  # scale pop for highlighted words
            sc = 1 + 0.18 * (1 - ease(age / 0.25))
            wim = Image.new('RGBA', (int(ww) + 20, 90), (0, 0, 0, 0)); ImageDraw.Draw(wim).text((10, 4), w, font=fCapW, fill=col + (a,))
            wim = wim.resize((int(wim.width * sc), int(wim.height * sc)), Image.LANCZOS)
            band.alpha_composite(wim, (int(x - 10 - (wim.width - ww - 20) / 2), int(28 - (wim.height - 90) / 2)))
        else:
            bd.text((x, 32 - lift), w, font=fCapW, fill=col + (int(a * k),))
        x += ww + sp
    band = shadowed(band, 8, 0.35)
    L.alpha_composite(band, ((W - band.width) // 2, y0 - 20 + int((1 - k) * 14)))


def chrome(L, t):
    if t >= SC[-1][0]: return
    pill = Image.new('RGBA', (330, 76), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((0, 0, 329, 75), radius=38, fill=CREAM + (235,)); pill.alpha_composite(LOGO_S, (7, 7))
    pd.text((82, 20), "@vkdietclub", font=fPill, fill=DEEP); L.alpha_composite(pill, (44, 230))
    d = ImageDraw.Draw(L); lab = "AI avatar"; lw = d.textlength(lab, font=fLab)
    d.rounded_rectangle((W - 44 - lw - 32, 246, W - 44, 292), radius=23, fill=(0, 0, 0, 120))
    d.text((W - 44 - lw - 16, 254), lab, font=fLab, fill=(255, 255, 255, 235))


def shake(L, t):
    for t0, dur, amp in [(0.84, 0.16, 10), (1.70, 0.28, 16), (21.58, 0.12, 8), (23.32, 0.12, 8), (24.92, 0.14, 9)]:
        if t0 <= t < t0 + dur:
            r = np.random.default_rng(int(t * 97)); dx, dy = (r.normal(0, amp * (1 - (t - t0) / dur), 2)).astype(int)
            return ImageOps.expand(L, border=24, fill=(0, 0, 0, 0)).crop((24 - dx, 24 - dy, 24 - dx + W, 24 - dy + H))
    return L


def frame_at(fr, al, t):
    s0, name = scene_at(t)
    L = render(name, fr, al, t)
    idx = [s for s, _ in SC].index(s0)
    if idx > 0 and t < s0 + TR:
        kind = TRANS[s0]; p = (t - s0) / TR; prev = render(SC[idx - 1][1], fr, al, t)
        if kind == 'tear':
            prof = torn_edge_profile(idx) * 2.2; yl = H * (1 - ease(p)) * 1.08 - 40
            m = (np.arange(H)[:, None] > (yl + prof[None, :])).astype(np.uint8) * 255
            prev.paste(L, (0, 0), Image.fromarray(m, 'L'))
            ImageDraw.Draw(prev).line([(x, float(yl + prof[x])) for x in range(0, W, 4)], fill=(255, 253, 246), width=10)
            L = prev
        elif kind == 'whip':
            e = ease(p); off = int(W * e)
            comp = Image.new('RGBA', (W, H)); comp.alpha_composite(prev, (-off, 0)); comp.alpha_composite(L, (W - off, 0))
            a = np.asarray(comp); kx = int(1 + 60 * np.sin(np.pi * p))
            L = Image.fromarray(cv2.blur(a, (kx, 1)))
        elif kind == 'flash':
            L = Image.blend(L.convert('RGB'), Image.new('RGB', (W, H), (255, 250, 235)), float(max(0, 1 - p * 1.6))).convert('RGBA')
    captions(L, t, name); chrome(L, t)
    return shake(L, t).convert('RGB')


# ---------- sound design ----------
def sfx(path):
    sr = 48000; n = int(TOTAL * sr); a = np.zeros(n, np.float32); rng = np.random.default_rng(9)
    def add(sig, t0):
        i = int(t0 * sr); m = len(a[i:i + len(sig)]); a[i:i + m] += sig[:m]
    def pop(g=0.2):
        L_ = int(0.09 * sr); tt = np.arange(L_) / sr; f = 900 * np.exp(-tt * 28) + 260
        return (np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 45) * g).astype(np.float32)
    def whoosh(d=0.32, g=0.16):
        L_ = int(d * sr); x = rng.standard_normal(L_).astype(np.float32); x = np.convolve(x, np.ones(18) / 18, 'same')
        return x * np.sin(np.linspace(0, np.pi, L_)) ** 2 * g * 3
    def rip():
        L_ = int(0.34 * sr); x = rng.standard_normal(L_).astype(np.float32); x -= np.convolve(x, np.ones(6) / 6, 'same')
        cr = (rng.random(L_) < 0.02) * rng.standard_normal(L_) * 2.5
        return ((x + cr) * (np.linspace(0, 1, L_) ** 0.5) * np.exp(-np.linspace(0, 3, L_)) * 0.16).astype(np.float32)
    def thud(g=0.5):
        L_ = int(0.25 * sr); tt = np.arange(L_) / sr; f = 120 * np.exp(-tt * 12) + 45
        return (np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 16) * g).astype(np.float32)
    def ding(fq=1760, g=0.12):
        L_ = int(0.6 * sr); tt = np.arange(L_) / sr
        return ((np.sin(2 * np.pi * fq * tt) + 0.4 * np.sin(2 * np.pi * fq * 2.01 * tt)) * np.exp(-tt * 6) * g).astype(np.float32)
    def scratch():
        L_ = int(0.35 * sr); tt = np.arange(L_) / sr; f = 2200 * np.exp(-tt * 9) + 300
        x = rng.standard_normal(L_).astype(np.float32) * 0.5 + np.sign(np.sin(2 * np.pi * np.cumsum(f) / sr))
        x = np.convolve(x, np.ones(8) / 8, 'same')
        return (x * np.exp(-tt * 6) * 0.14).astype(np.float32)
    def riser(d=0.6):
        L_ = int(d * sr); x = rng.standard_normal(L_).astype(np.float32)
        k = np.linspace(40, 3, L_).astype(int); y = np.array([x[max(0, i - k[i]):i + 1].mean() for i in range(L_)], np.float32)
        return y * np.linspace(0, 1, L_) ** 2 * 0.5
    add(thud(0.45), 0.0); add(thud(0.55), 0.84); add(scratch(), 1.65); add(thud(0.4), 1.70)
    for t0 in [1.84, 4.64, 6.06, 7.48, 7.76, 9.24, 10.70, 11.80, 13.29, 13.64, 14.24, 18.48 - 0.6, 26.06, 26.66, 27.56, 29.03]: add(pop(), t0)
    for t0 in [8.06, 16.56, 18.98]: add(ding(), t0)
    for c in CARDS: add(whoosh(0.25, 0.12), c[2] - 0.05); add(thud(0.5), c[3])
    for s0, kind in TRANS.items():
        add(rip() if kind == 'tear' else whoosh() if kind == 'whip' else thud(0.3), s0 - (0.12 if kind == 'whip' else 0))
    add(riser(0.6), 19.05)
    a = np.clip(a, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 32767).astype(np.int16).tobytes())


def frames():
    dv = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', AV, '-vf', f'fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    da = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', ALPHA, '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    lf = la = None
    while True:
        b = dv.stdout.read(W * H * 3); c = da.stdout.read(W * H)
        if len(b) == W * H * 3: lf = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        if len(c) == W * H: la = np.frombuffer(c, np.uint8).reshape(H, W)
        yield lf, la


if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        want = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]
        for i, (fr, al) in enumerate(frames()):
            t = i / FPS
            for w_ in want:
                if abs(t - w_) < 0.5 / FPS: frame_at(fr, al, t).save(out.replace('.mp4', f'_{w_:05.2f}.jpg'), quality=88)
            if t > max(want): break
        sys.exit()
    sp = G + 'sfx2.wav'; sfx(sp)
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', VOICE, '-i', sp,
                            '-filter_complex', '[1:a]aresample=48000,apad[v];[2:a]aresample=48000[s];[v][s]amix=inputs=2:weights=1 0.85:normalize=0:duration=first,alimiter=limit=0.9[a]',
                            '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '18', '-maxrate', '14M', '-bufsize', '28M',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', str(TOTAL), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i, (fr, al) in enumerate(frames()):
        if i >= TOTAL * FPS: break
        enc.stdin.write(frame_at(fr, al, i / FPS).tobytes())
    enc.stdin.close(); enc.wait(); print('done', out)
