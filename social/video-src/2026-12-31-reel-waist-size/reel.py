"""Reel: 'Your belt size is a health test' (script #1)
Avatar (MAGI-2) + papercut graphics, mixing full-screen avatar, split screen and full papercut scenes.
usage: reel.py out.mp4 [--preview t1,t2,...] [--still]   (--still uses the avatar still instead of the video)"""
import sys, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H, FPS = 1080, 1920, 30
TOTAL = 30.0
G = '/tmp/claude-0/s/885751222130/scratchpad/r1/gen/'
AV = G + 'avatar.mp4'
STILL = '/tmp/claude-0/s/885751222130/scratchpad/v1/gen/avatar_still.png'
VOICE = G + 'voice_final.wav'
LOGO = '/home/user/vk_dietclub/brand/logo/dietclub-logo-800.png'
FD = '/usr/share/fonts/opentype/inter/'
F = lambda n, s: ImageFont.truetype(FD + n, s)
fCap, fRib, fTag, fTagS, fCard, fCardB, fSmall, fPill, fLab, fBtn, fEnd, fEndS = (
    F('InterDisplay-ExtraBold.otf', 56), F('InterDisplay-Black.otf', 50), F('InterDisplay-Black.otf', 50),
    F('Inter-Bold.otf', 30), F('InterDisplay-ExtraBold.otf', 60), F('InterDisplay-Black.otf', 64),
    F('Inter-SemiBold.otf', 24), F('Inter-ExtraBold.otf', 30), F('Inter-Bold.otf', 26),
    F('InterDisplay-Black.otf', 46), F('InterDisplay-Black.otf', 72), F('InterDisplay-Bold.otf', 38))
AMBER, DEEP, CREAM, GREEN, BROWN, MAROON, TEAL = (244, 168, 58), (13, 59, 44), (253, 248, 238), (31, 107, 79), (58, 40, 30), (150, 52, 44), (28, 110, 112)
SAFE_T, SAFE_B = 230, H - 420
SPLIT_Y = 860  # avatar on top, paper panel below

# ---------------- timeline (from word timings of the voice) ----------------
SC = [(0.0, 'full'), (5.10, 'splitA'), (13.40, 'paper'), (19.75, 'splitB'), (25.85, 'full2'), (28.55, 'end')]
TR = 0.36  # paper-tear transition length (ends at the scene start)
CAPS = [(0.00, "Your weight is *normal*\u2026"), (1.20, "\u2026but your *belt*"), (3.16, "is telling a *different* story"),
        (5.36, "Indians store fat around the *belly*"), (6.84, "even when the *scale* looks fine"),
        (9.38, "And belly fat is linked to"), (11.34, "*diabetes* and *heart disease*"),
        (13.50, "So take a *tape*"), (14.56, "Measure at your *belly button*"),
        (16.12, "Men: stay below *90 cm*"), (18.42, "Women: below *80 cm*"), (19.86, "Remember\u2026"),
        (20.10, "*Weight* lies"), (22.66, "*Fat %* tells"), (24.28, "the *waist* warns"),
        (25.92, "Measure yours *today*"), (27.48, "and follow *DietClub*"), (28.55, None)]
POPS = [0.45, 2.42, 5.36, 6.64, 9.92, 11.34, 12.44, 13.70, 14.56, 16.12, 18.42, 20.10, 22.66, 24.38, 25.92, 27.48, 28.9]
TEARS = [s for s, _ in SC[1:]]


def ease(x):
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3


def back(x):
    x = min(max(x, 0), 1); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def scene_at(t):
    cur = SC[0]
    for s in SC:
        if t >= s[0]: cur = s
    return cur


# ---------------- assets ----------------
def cutout(path, box=None):
    """key out the flat cream background of a papercut render; keeps soft shadows as partial alpha"""
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    corners = np.concatenate([a[:20, :20].reshape(-1, 3), a[:20, -20:].reshape(-1, 3), a[-20:, :20].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)])
    bgc = np.median(corners, 0)
    d = np.sqrt(((a - bgc) ** 2).sum(-1))
    al = np.clip((d - 10) / 34, 0, 1)
    rgba = np.dstack([a, al * 255]).astype(np.uint8)
    out = Image.fromarray(rgba, 'RGBA')
    bb = Image.fromarray((al > 0.08).astype(np.uint8) * 255).getbbox()
    return out.crop(bb)


def fit(im, w=None, h=None):
    if w and h:
        s = min(w / im.width, h / im.height)
    else:
        s = (w / im.width) if w else (h / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


bgimg = Image.open(G + 'bg.png').convert('RGB')
PAPER_FULL = bgimg.resize((W, H), Image.LANCZOS)
cream_src = bgimg.crop((0, 0, bgimg.width, int(bgimg.height * 0.5)))
PANEL = cream_src.resize((W, H - SPLIT_Y), Image.LANCZOS)
green_src = bgimg.crop((0, int(bgimg.height * 0.62), bgimg.width, bgimg.height))
END_BG = green_src.resize((W, H), Image.LANCZOS)

A_SCALE = fit(cutout(G + 'scale.png'), h=300)
A_MAN = fit(cutout(G + 'man.png'), h=400)
A_TAPE = fit(cutout(G + 'tape.png'), w=600)
A_ICONS = fit(cutout(G + 'icons.png'), w=460)
A_BELT = fit(cutout(G + 'belt.png'), w=420)
logo = Image.open(LOGO).convert('RGBA')
LOGO_S = logo.resize((62, 62), Image.LANCZOS)
LOGO_L = logo.resize((260, 260), Image.LANCZOS)
TH_SCALE, TH_MAN, TH_TAPE = fit(A_SCALE, h=110), fit(A_MAN, h=120), fit(A_TAPE, h=100)


def shadowed(L, blur=10, op=0.45, off=(0, 6)):
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(blur))
    S = Image.new('RGBA', L.size, (0, 0, 0, 0)); S.putalpha(sh.point(lambda v: int(v * op)))
    S = ImageOps.expand(S, border=0); out = Image.new('RGBA', L.size, (0, 0, 0, 0))
    out.alpha_composite(S, (off[0], off[1]) if off[1] < L.size[1] else (0, 0)); out.alpha_composite(L)
    return out


def sticker(text, fill, fg=(255, 255, 255), font=fTag, pad=(34, 16), angle=-3, border=True):
    tw = font.getlength(text); asc, desc = font.getmetrics(); th = asc + desc
    w, h = int(tw + pad[0] * 2), int(th + pad[1] * 2)
    im = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if border: d.rounded_rectangle((0, 0, w + 15, h + 15), radius=16, fill=(255, 253, 246, 255))
    d.rounded_rectangle((8, 8, w + 7, h + 7), radius=12, fill=fill + (255,))
    d.text((8 + pad[0], 8 + pad[1] - 2), text, font=font, fill=fg)
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    return shadowed(ImageOps.expand(im, border=14, fill=(0, 0, 0, 0)), 8, 0.35, (0, 5))


def ribbon(text, fill=DEEP, fg=CREAM, font=fRib):
    tw = font.getlength(text); w, h = int(tw + 110), 92
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    n = 26
    d.polygon([(0, 0), (w, 0), (w - n, h / 2), (w, h), (0, h), (n, h / 2)], fill=fill + (255,))
    d.text(((w - tw) / 2, 16), text, font=font, fill=fg)
    return shadowed(ImageOps.expand(im, border=16, fill=(0, 0, 0, 0)), 8, 0.35, (0, 5))


def popped(im, k, out=1.0):
    s = max(0.02, k)
    im2 = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    if out < 1: im2.putalpha(im2.split()[3].point(lambda v: int(v * out)))
    return im2


def place(L, im, cx, cy, t0, t, dur=0.32, out=1.0):
    """pop an element in at t0 (ease-out-back), centred on (cx, cy)"""
    if t < t0: return
    im2 = popped(im, back((t - t0) / dur), out)
    L.alpha_composite(im2, (int(cx - im2.width / 2), int(cy - im2.height / 2)))


# pre-built stickers
S_NORMAL = sticker("WEIGHT: NORMAL \u2713", GREEN, angle=-4)
S_BUT = sticker("BUT\u2026", MAROON, angle=5)
S_BELLY = sticker("BELLY FAT", AMBER, fg=DEEP, angle=-5)
S_DIAB = sticker("DIABETES", MAROON, angle=-3)
S_HEART = sticker("HEART DISEASE", MAROON, angle=3)
S_MEN = sticker("MEN  < 90 cm", TEAL, font=fCardB, angle=-3, pad=(40, 20))
S_WOMEN = sticker("WOMEN  < 80 cm", AMBER, fg=DEEP, font=fCardB, angle=2, pad=(40, 20))
S_HOW = sticker("at the belly button \u00b7 breathe out", CREAM, fg=DEEP, font=fTagS, angle=0, pad=(24, 10), border=False)
S_TODAY = sticker("MEASURE YOURS TODAY", AMBER, fg=DEEP, font=fBtn, angle=-3, pad=(36, 18))
R_WHY = ribbon("WHY THE WAIST?")
R_MEASURE = ribbon("HOW TO CHECK", fill=MAROON)
R_REMEMBER = ribbon("REMEMBER THIS")


def card_row(word, verdict, thumb, vcol):
    w, h = 900, 132
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=22, fill=(255, 252, 244, 255), outline=(222, 210, 186, 255), width=3)
    im.alpha_composite(thumb, (24 + (120 - thumb.width) // 2, (h - thumb.height) // 2))
    d.text((170, 30), word, font=fCardB, fill=DEEP)
    vt = sticker(verdict, vcol, fg=(255, 255, 255) if vcol != AMBER else DEEP, font=fCardB, angle=-4, pad=(26, 8), border=False)
    im.alpha_composite(vt, (w - vt.width - 6, (h - vt.height) // 2))
    return shadowed(ImageOps.expand(im, border=14, fill=(0, 0, 0, 0)), 9, 0.3, (0, 6))


C_W = card_row("Weight", "LIES", TH_SCALE, MAROON)
C_F = card_row("Fat %", "TELLS", TH_MAN, TEAL)
C_X = card_row("Waist", "WARNS", TH_TAPE, AMBER)


def torn_edge_profile(seed, n=W):
    rng = np.random.default_rng(seed)
    p = np.cumsum(rng.normal(0, 2.2, n)); p -= np.linspace(p[0], p[-1], n)
    p += 5 * np.sin(np.linspace(0, 7, n) + seed)
    return p


EDGE_SPLIT = torn_edge_profile(7)


def draw_split_edge(L, y0):
    """white torn-paper fibre edge with shadow between avatar and panel"""
    d = ImageDraw.Draw(L)
    pts_top = [(x, y0 + EDGE_SPLIT[x] - 6) for x in range(0, W, 6)] + [(W, y0 + EDGE_SPLIT[-1] - 6)]
    poly = pts_top + [(W, y0 + 40), (0, y0 + 40)]
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x, y - 6) for x, y in pts_top] + [(W, y0 + 40), (0, y0 + 40)], fill=(0, 0, 0, 90))
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d.polygon(poly, fill=(255, 254, 249, 255))


# ---------------- avatar source ----------------
FACE_Y = 760  # face centre in the 1080x1920 avatar frame (set after checking the MAGI frame)


def avatar_full(fr, z, t):
    im = Image.fromarray(fr)
    if abs(z - 1) > 1e-3:
        w, h = int(W / z), int(H / z); cx, cy = W // 2, FACE_Y
        x0 = int(np.clip(cx - w / 2, 0, W - w)); y0 = int(np.clip(cy - h * FACE_Y / H, 0, H - h))
        im = im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.LANCZOS)
    return im.convert('RGBA')


def avatar_top(fr):
    """avatar for the split screen: slight zoom, face centred in the top panel"""
    im = Image.fromarray(fr); z = 1.06
    w, h = int(W / z), int(SPLIT_Y / z)
    y0 = int(np.clip(FACE_Y - h * 0.52, 0, H - h)); x0 = (W - w) // 2
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((W, SPLIT_Y), Image.LANCZOS).convert('RGBA')


def circle_pip(fr, d=300):
    im = Image.fromarray(fr); s = 640
    x0 = (W - s) // 2; y0 = int(np.clip(FACE_Y - s * 0.45, 0, H - s))
    c = im.crop((x0, y0, x0 + s, y0 + s)).resize((d, d), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', (d, d), 0); ImageDraw.Draw(m).ellipse((0, 0, d - 1, d - 1), fill=255); c.putalpha(m)
    ring = Image.new('RGBA', (d + 20, d + 20), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse((0, 0, d + 19, d + 19), fill=(255, 253, 246, 255))
    ring.alpha_composite(c, (10, 10))
    return shadowed(ImageOps.expand(ring, border=16, fill=(0, 0, 0, 0)), 10, 0.4, (0, 6))


# ---------------- scenes ----------------
def zoom_full(t):
    if t < 0.6: return 1.14 - 0.14 * ease(t / 0.6)
    if t >= 2.42: return 1.0 + 0.07 * ease((t - 2.42) / 0.25)
    return 1.0


def render_scene(name, fr, t):
    if name == 'full':
        L = avatar_full(fr, zoom_full(t), t)
        if t < 2.42:
            place(L, S_NORMAL, 540, 1265, 0.45, t)
        else:
            place(L, S_NORMAL, 540, 1265, 0.45, t, out=max(0, 1 - ease((t - 2.42) / 0.2)))
            place(L, A_BELT, 560, 1250, 2.42, t, 0.35)
            place(L, S_BUT, 330, 1130, 2.42, t)
        return L
    if name == 'splitA':
        L = Image.new('RGBA', (W, H)); L.paste(avatar_top(fr), (0, 0)); L.paste(PANEL, (0, SPLIT_Y))
        draw_split_edge(L, SPLIT_Y)
        place(L, R_WHY, 540, SPLIT_Y + 78, SC[1][0] + 0.05, t)
        place(L, A_MAN, 220, SPLIT_Y + 335, 5.36, t, 0.4)
        place(L, S_BELLY, 330, SPLIT_Y + 290, 6.64, t)
        place(L, A_ICONS, 770, SPLIT_Y + 255, 9.92, t)
        place(L, S_DIAB, 690, SPLIT_Y + 400, 11.34, t)
        place(L, S_HEART, 820, SPLIT_Y + 478, 12.44, t)
        return L
    if name == 'paper':
        L = PAPER_FULL.convert('RGBA').copy()
        place(L, R_MEASURE, 540, 335, SC[2][0] + 0.05, t)
        dd = ImageDraw.Draw(L); src = "Cut-offs: Indian consensus guidelines (Misra et al., 2009)"
        sw = fSmall.getlength(src); dd.text(((W - sw) / 2, 400), src, font=fSmall, fill=(110, 90, 70, int(255 * ease((t - SC[2][0]) / 0.4))))
        place(L, A_TAPE, 650, 740, 13.70, t, 0.4)
        place(L, circle_pip(fr), 185, 790, SC[2][0] + 0.1, t)
        place(L, S_HOW, 640, 1110, 14.56, t)
        place(L, S_MEN, 540, 1215, 16.12, t)
        place(L, S_WOMEN, 540, 1335, 18.42, t)
        return L
    if name == 'splitB':
        L = Image.new('RGBA', (W, H)); L.paste(avatar_top(fr), (0, 0)); L.paste(PANEL, (0, SPLIT_Y))
        draw_split_edge(L, SPLIT_Y)
        place(L, R_REMEMBER, 540, SPLIT_Y + 78, SC[3][0] + 0.05, t)
        for c, t0, y in [(C_W, 20.10, SPLIT_Y + 200), (C_F, 22.66, SPLIT_Y + 334), (C_X, 24.38, SPLIT_Y + 468)]:
            place(L, c, 540, y, t0, t, 0.34)
        return L
    if name == 'full2':
        z = 1.08 - 0.08 * ease((t - SC[4][0]) / 0.5)
        L = avatar_full(fr, z, t)
        place(L, S_TODAY, 540, 1140, 25.92, t)
        if t >= 27.48:
            k = back((t - 27.48) / 0.35); bw, bh = 560, 108
            btn = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
            bd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=54, fill=DEEP)
            tx = "+  FOLLOW DIETCLUB"; tw = bd.textlength(tx, font=fBtn); bd.text(((bw - tw) / 2, 26), tx, font=fBtn, fill=CREAM)
            p = max(0.05, k) * ((1 + 0.035 * np.sin((t - 27.83) * 9)) if t > 27.83 else 1)
            btn = shadowed(ImageOps.expand(btn.resize((max(1, int(bw * p)), max(1, int(bh * p))), Image.LANCZOS), border=14, fill=(0, 0, 0, 0)))
            L.alpha_composite(btn, ((W - btn.width) // 2, 1250 - btn.height // 2))
        return L
    if name == 'end':
        L = END_BG.convert('RGBA').copy(); d = ImageDraw.Draw(L)
        lg = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(lg).ellipse((0, 0, 299, 299), fill=CREAM + (255,)); lg.alpha_composite(LOGO_L, (20, 20))
        place(L, shadowed(lg, 12, 0.4), 540, 700, SC[5][0] + 0.05, t, 0.4)
        place(L, ribbon("DietClub", fill=AMBER, fg=DEEP, font=fEnd), 540, 960, 28.75, t)
        place(L, sticker("@vkdietclub  \u00b7  FOLLOW", CREAM, fg=DEEP, font=fBtn, angle=-2), 540, 1110, 28.9, t)
        a = int(255 * ease((t - 29.1) / 0.4))
        for i, ln in enumerate(["Simple Indian nutrition,", "backed by science."]):
            tw = fEndS.getlength(ln); d.text(((W - tw) / 2, 1230 + i * 52), ln, font=fEndS, fill=CREAM + (a,))
        return L


def caption(L, t):
    cur = None
    for i, (s, txt) in enumerate(CAPS):
        if t >= s: cur = (s, txt)
    if not cur or cur[1] is None: return
    s, txt = cur
    parts = txt.split('*'); segs = [(p, i % 2 == 1) for i, p in enumerate(parts) if p]
    d = ImageDraw.Draw(L)
    tw = sum(fCap.getlength(p) for p, _ in segs)
    k = ease((t - s) / 0.14); bw, bh = int(tw + 60), 92
    y = 1408 + int((1 - k) * 14)
    band = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    bd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=16, fill=BROWN + (int(238 * k),))
    x = 30
    for p, hi in segs:
        bd.text((x, 12), p, font=fCap, fill=(AMBER if hi else (255, 250, 240)) + (int(255 * k),)); x += fCap.getlength(p)
    L.alpha_composite(shadowed(ImageOps.expand(band, border=12, fill=(0, 0, 0, 0)), 8, 0.35), ((W - bw) // 2 - 12, y - 12))


def chrome(L, t):
    if t >= SC[5][0]: return
    pill = Image.new('RGBA', (330, 76), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((0, 0, 329, 75), radius=38, fill=CREAM + (235,)); pill.alpha_composite(LOGO_S, (7, 7))
    pd.text((82, 20), "@vkdietclub", font=fPill, fill=DEEP)
    L.alpha_composite(pill, (44, SAFE_T))
    d = ImageDraw.Draw(L); lab = "AI avatar"; lw = d.textlength(lab, font=fLab)
    d.rounded_rectangle((W - 44 - lw - 32, SAFE_T + 16, W - 44, SAFE_T + 62), radius=23, fill=(0, 0, 0, 120))
    d.text((W - 44 - lw - 16, SAFE_T + 24), lab, font=fLab, fill=(255, 255, 255, 235))


def tear_mask(p, seed):
    """paper tear wipe: new scene revealed from the bottom up with a ragged edge"""
    prof = torn_edge_profile(seed) * 2.2
    yline = H * (1 - ease(p)) * 1.08 - 40
    ys = np.arange(H)[:, None]
    m = (ys > (yline + prof[None, :])).astype(np.uint8) * 255
    return Image.fromarray(m, 'L'), yline + prof


def frame_at(fr, t):
    s0, name = scene_at(t)
    L = render_scene(name, fr, t)
    # transition into this scene
    idx = [s for s, _ in SC].index(s0)
    if idx > 0 and t < s0 + TR:
        prev = render_scene(SC[idx - 1][1], fr, t)
        m, edge = tear_mask((t - s0) / TR, idx)
        prev.paste(L, (0, 0), m)
        d = ImageDraw.Draw(prev)
        pts = [(x, float(edge[x])) for x in range(0, W, 4)]
        d.line(pts, fill=(255, 253, 246), width=10)
        L = prev
    caption(L, t); chrome(L, t)
    return L.convert('RGB')


# ---------------- sound ----------------
def sfx(path):
    sr = 48000; n = int(TOTAL * sr); a = np.zeros(n, np.float32); rng = np.random.default_rng(5)
    for t0 in POPS:
        L_ = int(0.09 * sr); tt = np.arange(L_) / sr
        f = 900 * np.exp(-tt * 28) + 260
        s = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 45) * 0.20
        i = int(t0 * sr); a[i:i + L_] += s[:max(0, min(L_, n - i))]
    for t0 in TEARS:  # paper rip: crackly band-passed noise
        L_ = int(0.34 * sr); noise = rng.standard_normal(L_).astype(np.float32)
        noise = noise - np.convolve(noise, np.ones(6) / 6, mode='same')
        crackle = (rng.random(L_) < 0.02).astype(np.float32) * rng.standard_normal(L_) * 2.5
        env = (np.linspace(0, 1, L_) ** 0.5) * np.exp(-np.linspace(0, 3, L_)) * 0.16
        seg = (noise + crackle) * env
        i = int(t0 * sr); m = len(a[i:i + L_]); a[i:i + m] += seg[:m]
    a = np.clip(a, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 32767).astype(np.int16).tobytes())


def frames():
    if '--still' in sys.argv:
        st = np.asarray(Image.open(STILL).convert('RGB').resize((W, H), Image.LANCZOS))
        while True: yield st
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', AV, '-vf', f'fps={FPS},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4',
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    last = None
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            while True: yield last
        last = np.frombuffer(b, np.uint8).reshape(H, W, 3); yield last


if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        want = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]
        for i, fr in enumerate(frames()):
            t = i / FPS
            for w_ in want:
                if abs(t - w_) < 0.5 / FPS: frame_at(fr, t).save(out.replace('.mp4', f'_{w_:05.2f}.jpg'), quality=88)
            if t > max(want): break
        sys.exit()
    sfxp = G + 'sfx.wav'; sfx(sfxp)
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', VOICE, '-i', sfxp,
                            '-filter_complex', '[1:a]aresample=48000,apad[v];[2:a]aresample=48000[s];[v][s]amix=inputs=2:weights=1 0.9:normalize=0:duration=first,alimiter=limit=0.9[a]',
                            '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '18', '-maxrate', '12M', '-bufsize', '24M',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', str(TOTAL), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i, fr in enumerate(frames()):
        if i >= TOTAL * FPS: break
        enc.stdin.write(frame_at(fr, i / FPS).tobytes())
    enc.stdin.close(); enc.wait(); print('done', out)
