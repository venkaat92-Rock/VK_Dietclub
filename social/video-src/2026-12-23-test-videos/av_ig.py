"""Instagram Reels edit of the AI avatar clip.
- all text/graphics inside the Reels safe area (top 230 px, bottom 420 px, right 130 px kept clear of UI)
- hook headline + zoom-out intro, zoom punches on each sentence
- benefit tick chips, food cards with protein grams, follow button, soft pops/whooshes
usage: av_ig.py out.mp4 [--preview t1,t2,..] [--cover cover.jpg]"""
import sys, subprocess, numpy as np, cv2, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 24
SRC = '/tmp/claude-0/s/885751222130/scratchpad/v1/gen/avatar_raw.mp4'
LOGO = '/home/user/vk_dietclub/brand/logo/dietclub-logo-800.png'
FD = '/usr/share/fonts/opentype/inter/'
fCap = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 84)
fHook = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 64)
fHookS = ImageFont.truetype(FD + 'InterDisplay-Bold.otf', 38)
fH = ImageFont.truetype(FD + 'Inter-ExtraBold.otf', 30)
fS = ImageFont.truetype(FD + 'Inter-Bold.otf', 26)
fChip = ImageFont.truetype(FD + 'InterDisplay-ExtraBold.otf', 40)
fCardT = ImageFont.truetype(FD + 'InterDisplay-ExtraBold.otf', 34)
fCardG = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 56)
fCardS = ImageFont.truetype(FD + 'Inter-SemiBold.otf', 24)
fC = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 46)
EMO = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
AMBER, DEEP, CREAM, GREEN = (244, 168, 58), (13, 59, 44), (253, 248, 238), (31, 107, 79)
logo = Image.open(LOGO).convert('RGBA').resize((62, 62), Image.LANCZOS)

SAFE_T, SAFE_B, SAFE_R = 230, H - 420, W - 130

WORDS = [("Don't", 0.00), ("skip", 0.84), ("BREAKFAST", 1.12, 1),
         ("A", 2.30), ("PROTEIN-RICH", 2.34, 1), ("breakfast", 2.98),
         ("keeps", 3.58), ("you", 3.98), ("FULL", 4.22, 1), ("longer", 4.50),
         ("cuts", 5.36), ("mid-morning", 5.64), ("CRAVINGS", 6.34, 1),
         ("and", 7.38), ("gives", 7.52), ("you", 7.80), ("STEADY", 8.06, 1), ("ENERGY", 8.50, 1),
         ("Try", 9.72), ("BESAN", 9.96, 1), ("CHILLA", 10.46, 1),
         ("EGGS", 11.24, 1), ("or", 11.60), ("PANEER", 12.02, 1), ("BHURJI", 12.44, 1),
         ("Follow", 13.30), ("DIETCLUB", 13.60, 1), ("for", 14.18), ("more", 14.42)]
_b = [0, 3, 6, 10, 13, 18, 21, 23, 25, len(WORDS)]
LINES = [list(range(_b[i], _b[i + 1])) for i in range(len(_b) - 1)]
TOTAL = 15.0
line_t = [(WORDS[ln[0]][1], WORDS[LINES[i + 1][0]][1] if i + 1 < len(LINES) else TOTAL) for i, ln in enumerate(LINES)]

# camera: (start, zoom) per sentence; intro eases from 1.22
SHOTS = [(0.0, 1.06), (2.25, 1.00), (5.30, 1.10), (7.35, 1.00), (9.65, 1.08), (13.20, 1.14)]
CHIPS = [("\u2714", "Fuller for longer", 4.22), ("\u2714", "Fewer cravings", 6.34), ("\u2714", "Steady energy", 8.30)]
CARDS = [("\U0001FAD3", "Besan chilla", "~11 g", "2 chillas", 9.96),
         ("\U0001F95A", "2 eggs", "~12 g", "2 whole", 11.24),
         ("\U0001F9C0", "Paneer bhurji", "14\u201318 g", "100 g", 12.02)]
CTA = 13.25
POPS = [c[2] for c in CHIPS] + [c[4] for c in CARDS] + [CTA]
WHOOSH = [s for s, _ in SHOTS[1:]]


def ease(x):
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3


def back(x):  # ease-out-back for pops
    x = min(max(x, 0), 1); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def zoom_at(t):
    z = SHOTS[0][1]
    for s, zz in SHOTS:
        if t >= s: z = zz; st = s
    if t < SHOTS[1][0]:
        z = 1.22 + (SHOTS[0][1] - 1.22) * ease(t / 0.6)
    return z


def emoji(ch, size):
    im = Image.new('RGBA', (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((8, 4), ch, font=EMO, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)


EMOJI = {c[0]: emoji(c[0], 84) for c in CARDS}
EMOJI['\U0001F373'] = emoji('\U0001F373', 64)


def shadowed(L, blur=12, op=0.5):
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(blur))
    S = Image.new('RGBA', L.size, (0, 0, 0, 0)); S.putalpha(sh.point(lambda v: int(v * op)))
    return Image.alpha_composite(S, L)


def overlay(t):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # --- captions (lower third, above IG caption area) ---
    for li, (st, en) in enumerate(line_t):
        if st <= t < en:
            ln = LINES[li]; texts = [WORDS[i][0].upper() for i in ln]; sp = 24
            wd = [d.textlength(x, font=fCap) for x in texts]
            rows, cur, cw = [], [], 0
            for k, w in enumerate(wd):
                if cur and cw + sp + w > SAFE_R - 60: rows.append(cur); cur, cw = [], 0
                cur.append(k); cw += (sp if len(cur) > 1 else 0) + w
            rows.append(cur)
            pop = ease((t - st) / 0.12)
            ybase = 1395
            for r, row in enumerate(rows):
                rw = sum(wd[k] for k in row) + sp * (len(row) - 1); x = (SAFE_R + 40 - rw) / 2
                y = ybase - (len(rows) - 1 - r) * 100 + int((1 - pop) * 20)
                for k in row:
                    i = ln[k]; act = WORDS[i][1] <= t; hi = len(WORDS[i]) > 2
                    col = AMBER if (hi and act) else (255, 255, 255); a = 255 if act else 140
                    d.text((x, y), texts[k], font=fCap, fill=col + (a,), stroke_width=8, stroke_fill=(10, 25, 20, int(a * .95)))
                    x += wd[k] + sp
    # --- hook headline (0-2.2 s) ---
    if t < 2.25:
        k = back(t / 0.35) if t < 1.95 else 1 - ease((t - 1.95) / 0.3)
        hk = Image.new('RGBA', (760, 170), (0, 0, 0, 0)); hd = ImageDraw.Draw(hk)
        hd.rounded_rectangle((0, 0, 759, 169), radius=34, fill=CREAM + (245,))
        hk.alpha_composite(EMOJI['\U0001F373'], (28, 52))
        hd.text((112, 22), "WHY BREAKFAST", font=fHook, fill=DEEP)
        hd.text((114, 100), "matters more than you think", font=fHookS, fill=GREEN)
        s = max(0.01, k)
        hk = hk.resize((max(1, int(760 * s)), max(1, int(170 * s))), Image.LANCZOS)
        if t >= 1.95: hk.putalpha(hk.split()[3].point(lambda v: int(v * k)))
        L.alpha_composite(hk, ((SAFE_R + 40 - hk.width) // 2, 1080 + (170 - hk.height) // 2))
    # --- brand pill + AI label (top, below IG header) ---
    a = ease(t / 0.4)
    pill = Image.new('RGBA', (330, 76), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((0, 0, 329, 75), radius=38, fill=CREAM + (int(235 * a),))
    pill.alpha_composite(logo, (7, 7)); pd.text((82, 20), "@vkdietclub", font=fH, fill=DEEP + (int(255 * a),))
    L.alpha_composite(pill, (44, SAFE_T))
    lab = "AI avatar"; lw = d.textlength(lab, font=fS)
    d.rounded_rectangle((44, SAFE_T + 88, 44 + lw + 32, SAFE_T + 134), radius=23, fill=(0, 0, 0, int(130 * a)))
    d.text((60, SAFE_T + 96), lab, font=fS, fill=(255, 255, 255, int(230 * a)))
    # --- benefit chips (chest area, 4.2-9.6 s) ---
    if 4.2 <= t < 9.6:
        out = 1 - ease((t - 9.3) / 0.3) if t > 9.3 else 1
        y = 900
        for icon, txt, st in CHIPS:
            if t < st: continue
            k = back((t - st) / 0.3)
            tw = d.textlength(txt, font=fChip); cw_, ch_ = int(tw + 110), 80
            c = Image.new('RGBA', (cw_, ch_), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
            cd.rounded_rectangle((0, 0, cw_ - 1, ch_ - 1), radius=40, fill=CREAM + (240,))
            cd.ellipse((12, 12, 68, 68), fill=GREEN); cd.line([(26, 41), (36, 52), (55, 29)], fill=(255, 255, 255), width=7, joint='curve')
            cd.text((86, 16), txt, font=fChip, fill=DEEP)
            s = max(0.05, k); c = c.resize((max(1, int(cw_ * s)), max(1, int(ch_ * s))), Image.LANCZOS)
            if out < 1: c.putalpha(c.split()[3].point(lambda v: int(v * out)))
            L.alpha_composite(c, (60 + (cw_ - c.width) // 2, y + (ch_ - c.height) // 2))
            y += 96
    # --- food cards (9.9-13.2 s) ---
    if 9.9 <= t < 13.25:
        out = 1 - ease((t - 12.95) / 0.3) if t > 12.95 else 1
        cw_, ch_, gap = 282, 262, 22
        x0 = (SAFE_R + 40 - (3 * cw_ + 2 * gap)) // 2
        for j, (em, name, g, sub, st) in enumerate(CARDS):
            if t < st: continue
            k = back((t - st) / 0.32)
            c = Image.new('RGBA', (cw_, ch_), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
            cd.rounded_rectangle((0, 0, cw_ - 1, ch_ - 1), radius=30, fill=CREAM + (245,))
            e = EMOJI[em]; c.alpha_composite(e, ((cw_ - e.width) // 2, 14))
            nw = cd.textlength(name, font=fCardT); cd.text(((cw_ - nw) / 2, 104), name, font=fCardT, fill=DEEP)
            gw = cd.textlength(g, font=fCardG); cd.text(((cw_ - gw) / 2, 142), g, font=fCardG, fill=(206, 122, 18))
            sw = cd.textlength("protein \u00b7 " + sub, font=fCardS)
            cd.text(((cw_ - sw) / 2, 214), "protein \u00b7 " + sub, font=fCardS, fill=GREEN)
            s = max(0.05, k); c2 = c.resize((max(1, int(cw_ * s)), max(1, int(ch_ * s))), Image.LANCZOS)
            if out < 1: c2.putalpha(c2.split()[3].point(lambda v: int(v * out)))
            L.alpha_composite(c2, (x0 + j * (cw_ + gap) + (cw_ - c2.width) // 2, 1000 + (ch_ - c2.height) // 2))
    # --- follow CTA ---
    if t >= CTA:
        k = back((t - CTA) / 0.35); bw, bh = 540, 108
        btn = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
        bd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=54, fill=AMBER)
        tx = "+  FOLLOW DIETCLUB"; tw = bd.textlength(tx, font=fC)
        bd.text(((bw - tw) / 2, 26), tx, font=fC, fill=DEEP)
        p = max(0.05, k) * (1 + 0.035 * np.sin((t - CTA - 0.35) * 9) if t > CTA + 0.35 else 1)
        btn = btn.resize((max(1, int(bw * p)), max(1, int(bh * p))), Image.LANCZOS)
        L.alpha_composite(btn, ((SAFE_R + 40 - btn.width) // 2, 1110 + (bh - btn.height) // 2))
    return shadowed(L)


yy = np.mgrid[0:H, 0:W][0]
grad = (1 - 0.38 * np.clip((yy / H - 0.55) / 0.45, 0, 1) ** 1.3)[..., None]
FACE = (540, 700)  # zoom anchor (face centre in 1080x1920)


def frame_at(fr, t):
    z = zoom_at(t)
    if abs(z - 1) > 1e-3:
        M = np.float32([[z, 0, FACE[0] * (1 - z)], [0, z, FACE[1] * (1 - z)]])
        fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    fr = (fr.astype(np.float32) * grad).clip(0, 255).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(fr).convert('RGBA'), overlay(t)).convert('RGB')


def decode():
    return subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', SRC, '-vf', 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.55',
                             '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)


def sfx(path):
    sr = 48000; n = int(TOTAL * sr); a = np.zeros(n, np.float32); rng = np.random.default_rng(3)
    for t0 in POPS:  # soft bubble pop
        L_ = int(0.09 * sr); tt = np.arange(L_) / sr
        f = 900 * np.exp(-tt * 28) + 260
        s = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 45) * 0.22
        i = int(t0 * sr); a[i:i + L_] += s[:max(0, min(L_, n - i))]
    for t0 in WHOOSH:  # short airy whoosh ending on the cut
        L_ = int(0.22 * sr); noise = rng.standard_normal(L_).astype(np.float32)
        noise = np.convolve(noise, np.ones(24) / 24, mode='same')
        env = np.sin(np.linspace(0, np.pi, L_)) ** 2 * 0.10
        i = int((t0 - 0.16) * sr); seg = noise * env
        a[max(0, i):i + L_] += seg[max(0, -i):max(0, -i) + len(a[max(0, i):i + L_])]
    a = np.clip(a, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 32767).astype(np.int16).tobytes())


if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv or '--cover' in sys.argv:
        want = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')] if '--preview' in sys.argv else []
        cover_t = 0.9 if '--cover' in sys.argv else None
        dec = decode(); i = 0
        while True:
            b = dec.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            t = i / FPS; fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            for w_ in want:
                if abs(t - w_) < 0.5 / FPS: frame_at(fr, t).save(out.replace('.mp4', f'_{w_:05.2f}.jpg'), quality=90)
            if cover_t is not None and abs(t - cover_t) < 0.5 / FPS:
                cov = np.asarray(Image.fromarray(fr)); cover = Image.fromarray(cov).convert('RGBA')
                g = (np.asarray(cover).astype(np.float32)[..., :3] * grad).astype(np.uint8)
                cover = Image.fromarray(g).convert('RGBA'); cd = ImageDraw.Draw(cover)
                # title in the 3:4 grid-safe centre band (y 240-1680)
                band = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
                f1 = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 120); f2 = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 92)
                for txt, f, y, col in [("DON'T SKIP", f1, 1130, (255, 255, 255)), ("BREAKFAST", f1, 1262, AMBER), ("3 reasons + 3 Indian picks", ImageFont.truetype(FD + 'InterDisplay-ExtraBold.otf', 46), 1400, (255, 255, 255))]:
                    tw = bd.textlength(txt, font=f); bd.text(((W - tw) / 2, y), txt, font=f, fill=col, stroke_width=10 if f != f2 else 8, stroke_fill=(10, 25, 20))
                cover = Image.alpha_composite(cover, shadowed(band, 14, 0.55))
                pill = Image.new('RGBA', (330, 76), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
                pd.rounded_rectangle((0, 0, 329, 75), radius=38, fill=CREAM + (235,)); pill.alpha_composite(logo, (7, 7))
                pd.text((82, 20), "@vkdietclub", font=fH, fill=DEEP); cover.alpha_composite(pill, ((W - 330) // 2, 300))
                cover.convert('RGB').save(sys.argv[sys.argv.index('--cover') + 1], quality=92)
            i += 1
        sys.exit()
    sfx('/tmp/claude-0/s/885751222130/scratchpad/v1/work/sfx.wav')
    dec = decode()
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', SRC, '-i', '/tmp/claude-0/s/885751222130/scratchpad/v1/work/sfx.wav',
                            '-filter_complex', '[1:a]loudnorm=I=-14:TP=-2:LRA=9,aresample=48000[v];[2:a]aresample=48000[s];[v][s]amix=inputs=2:weights=1 0.9:normalize=0,alimiter=limit=0.9[a]',
                            '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', '17', '-maxrate', '12M', '-bufsize', '24M',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-t', str(TOTAL), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    i = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3 or i >= TOTAL * FPS: break
        enc.stdin.write(frame_at(np.frombuffer(b, np.uint8).reshape(H, W, 3), i / FPS).tobytes()); i += 1
    enc.stdin.close(); enc.wait(); print('frames', i)
