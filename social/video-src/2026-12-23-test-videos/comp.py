"""Video 1 compositor: real footage, matte, new backgrounds, jump cuts, captions, branding.
usage: comp.py out.mp4 [--preview t1,t2,...]"""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FPS = 30
SRC_FPS = 359 / 12
G = '/tmp/claude-0/s/885751222130/scratchpad/v1/gen/'
LOGO = '/home/user/vk_dietclub/brand/logo/dietclub-logo-800.png'
FONT_B = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
FONT_EB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
AMBER = (244, 168, 58)
DEEP = (13, 59, 44)

# (src_start, src_end, background, zoom)
SEGS = [
    (1.56, 5.90, 'bg_clinic.png', 1.00),
    (6.22, 9.10, 'bg_kitchen.png', 1.10),
    (9.56, 10.96, 'bg_kitchen.png', 1.00),
    (12.64, 16.22, 'bg_building.png', 1.08),
    (16.70, 18.18, 'bg_building.png', 1.00),
    (18.90, 20.26, 'bg_building.png', 1.12),
]
# words with source start times (whisper), grouped into caption lines
WORDS = [
    ("So", 1.56), ("I", 1.76), ("am", 2.02), ("your", 2.12),
    ("NUTRITION", 2.24, 1), ("ENTHUSIAST", 2.62, 1),
    ("I", 3.56), ("am", 3.62), ("going", 3.70), ("to", 3.80), ("post", 3.84),
    ("a", 4.16), ("video", 4.40), ("regarding", 4.64),
    ("the", 6.22), ("FOOD", 6.36, 1), ("that", 6.64), ("we", 6.90), ("eat", 7.12),
    ("and", 7.42), ("what", 7.96), ("is", 8.30), ("the", 8.46), ("BEST", 8.58, 1), ("FOOD", 8.94, 1),
    ("that", 9.60), ("we", 10.20), ("can", 10.38), ("eat", 10.50),
    ("If", 12.70), ("you", 13.30), ("need", 13.44), ("some", 13.62), ("valuable", 13.90), ("INSIGHTS", 14.44, 1),
    ("about", 15.02), ("the", 16.70), ("NUTRITION", 16.88, 1), ("around", 17.34), ("us", 17.66),
    ("please", 18.90), ("do", 19.06), ("FOLLOW", 19.28, 1), ("this", 19.54), ("page", 19.80),
]
_b = [0, 4, 6, 11, 14, 19, 25, 29, 35, 40, len(WORDS)]
LINES = [list(range(_b[i], _b[i + 1])) for i in range(len(_b) - 1)]

# timeline
offs, t = [], 0.0
for s, e, *_ in SEGS:
    offs.append(t); t += e - s
TOTAL = min(15.0, t)


def src_to_out(ts):
    for (s, e, *_), o in zip(SEGS, offs):
        if ts < e:
            return o + max(0.0, ts - s)
    return TOTAL


def out_to_seg(to):
    for i, ((s, e, *_), o) in enumerate(zip(SEGS, offs)):
        if to < o + (e - s) or i == len(SEGS) - 1:
            return i, s + (to - o), to - o
    raise ValueError


word_t = [src_to_out(w[1]) for w in WORDS]
# fix spoken "I am going to post a video regarding" -> keep words in spoken order; captions are a light paraphrase-free version
line_t = []
for li, ln in enumerate(LINES):
    st = word_t[ln[0]]
    en = word_t[LINES[li + 1][0]] if li + 1 < len(LINES) else TOTAL
    line_t.append((st, en))

# ---------- assets ----------
bgs = {}
for _, _, b, _ in SEGS:
    if b not in bgs:
        im = cv2.cvtColor(cv2.imread(G + b), cv2.COLOR_BGR2RGB)
        im = cv2.resize(im, (int(W * 1.12), int(H * 1.12)), interpolation=cv2.INTER_AREA)
        im = cv2.GaussianBlur(im, (0, 0), 9)
        im = im.astype(np.float32) / 255
        im = im * 0.84 + 0.02  # slightly darker so subject pops
        bgs[b] = im

logo = Image.open(LOGO).convert('RGBA').resize((132, 132), Image.LANCZOS)
fB = ImageFont.truetype(FONT_B, 92)
fHandle = ImageFont.truetype(FONT_EB, 34)
fCta = ImageFont.truetype(FONT_B, 50)


def ease(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def caption_layer(to):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    for li, (st, en) in enumerate(line_t):
        if st <= to < en:
            ln = LINES[li]
            words = [WORDS[i] for i in ln]
            texts = [w[0].upper() for w in words]
            sp = 26
            widths = [d.textlength(tx, font=fB) for tx in texts]
            # wrap into max 2 rows
            rows, cur, cw = [], [], 0
            for k, wdt in enumerate(widths):
                if cur and cw + sp + wdt > W - 120:
                    rows.append(cur); cur, cw = [], 0
                cur.append(k); cw += (sp if len(cur) > 1 else 0) + wdt
            rows.append(cur)
            pop = ease((to - st) / 0.12)
            y0 = int(H * 0.715) - (len(rows) - 1) * 56
            for r, row in enumerate(rows):
                rw = sum(widths[k] for k in row) + sp * (len(row) - 1)
                x = (W - rw) / 2
                y = y0 + r * 112 + int((1 - pop) * 22)
                for k in row:
                    i = ln[k]
                    active = word_t[i] <= to
                    hi = len(WORDS[i]) > 2
                    col = AMBER if hi and active else ((255, 255, 255) if active else (255, 255, 255))
                    alpha = 255 if active else 150
                    d.text((x, y), texts[k], font=fB, fill=col + (alpha,), stroke_width=9, stroke_fill=(10, 25, 20, int(alpha * 0.95)))
                    x += widths[k] + sp
    # soft drop shadow
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(10))
    S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); S.putalpha(sh.point(lambda v: int(v * 0.55)))
    return Image.alpha_composite(S, L)


def brand_layer(to):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    # top-left handle pill
    a = ease(to / 0.4)
    px, py = 44, 70
    pill = Image.new('RGBA', (370, 84), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((0, 0, 369, 83), radius=42, fill=(253, 248, 238, int(235 * a)))
    lg = logo.resize((70, 70), Image.LANCZOS)
    pill.alpha_composite(lg, (8, 7))
    pd.text((92, 22), "@vkdietclub", font=fHandle, fill=DEEP + (int(255 * a),))
    L.alpha_composite(pill, (px, py))
    # CTA in final segment
    cta_start = offs[5] + 0.25
    if to >= cta_start:
        k = ease((to - cta_start) / 0.35)
        bw, bh = 560, 116
        bx = (W - bw) // 2
        by = int(H * 0.865) + int((1 - k) * 80)
        btn = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(btn)
        pulse = 1 + 0.04 * np.sin((to - cta_start) * 9) if k >= 1 else 1
        bd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=58, fill=AMBER + (int(255 * k),))
        tx = "+  FOLLOW DIETCLUB"
        tw = bd.textlength(tx, font=fCta)
        bd.text(((bw - tw) / 2, 28), tx, font=fCta, fill=DEEP + (int(255 * k),))
        if pulse != 1:
            btn = btn.resize((int(bw * pulse), int(bh * pulse)), Image.LANCZOS)
            bx -= (btn.width - bw) // 2; by -= (btn.height - bh) // 2
        L.alpha_composite(btn, (bx, by))
    return L


def grade_fg(f):
    # brighten, lift warmth slightly, gentle contrast to match daylight plates
    f = np.power(np.clip(f, 0, 1), 0.86) * 1.06 + 0.01
    f[..., 0] *= 1.03; f[..., 2] *= 0.97
    f = np.clip(f, 0, 1)
    f = 0.5 + (f - 0.5) * 1.06
    return np.clip(f, 0, 1)


class Reader:
    def __init__(self, path, ch):
        self.cap = cv2.VideoCapture(path); self.ch = ch; self.idx = -1; self.frame = None

    def get(self, i):
        if i < self.idx or i > self.idx + 30:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, i); self.idx = i - 1
        while self.idx < i:
            ok, fr = self.cap.read()
            if not ok: break
            self.frame = fr; self.idx += 1
        return self.frame


src = Reader('/tmp/claude-0/s/885751222130/scratchpad/v1/work/fgr.mkv', 3)
mat = Reader('/tmp/claude-0/s/885751222130/scratchpad/v1/work/alpha.mkv', 1)
orig = Reader('/tmp/claude-0/s/885751222130/scratchpad/v1/in/src_rot.mkv', 3)


def render(to):
    si, ts, local = out_to_seg(to)
    s, e, bgname, z = SEGS[si]
    fi = int(round(ts * SRC_FPS))
    fo = orig.get(fi); al = mat.get(fi)
    fg = cv2.cvtColor(fo, cv2.COLOR_BGR2RGB)
    fg = cv2.flip(fg, 1); al = cv2.flip(al[..., 0] if al.ndim == 3 else al, 1)
    # scale to cover, then segment zoom (punch-in) + slow push
    zz = z * (1 + 0.025 * local / max(0.5, e - s))
    sc = W / fg.shape[1] * zz
    nw, nh = int(fg.shape[1] * sc), int(fg.shape[0] * sc)
    fgs = cv2.resize(fg, (nw, nh), interpolation=cv2.INTER_LANCZOS4)
    als = cv2.resize(al, (nw, nh), interpolation=cv2.INTER_LINEAR)
    cx, cy = nw / 2, nh * 0.32
    x0 = int(min(max(cx - W / 2, 0), nw - W)); y0 = int(min(max(cy - H * 0.32, 0), nh - H))
    if nh < H:
        y0 = 0
    fgs = fgs[y0:y0 + H, x0:x0 + W]; als = als[y0:y0 + H, x0:x0 + W]
    if fgs.shape[0] < H:  # pad bottom (should not happen)
        pad = H - fgs.shape[0]
        fgs = np.pad(fgs, ((0, pad), (0, 0), (0, 0)), mode='edge'); als = np.pad(als, ((0, pad), (0, 0)), mode='edge')
    # sharpen upscaled face a touch
    blur = cv2.GaussianBlur(fgs, (0, 0), 2.0)
    fgs = cv2.addWeighted(fgs, 1.35, blur, -0.35, 0)
    f = grade_fg(fgs.astype(np.float32) / 255)
    a = als.astype(np.float32) / 255
    a = cv2.GaussianBlur(a, (0, 0), 1.6)
    a = np.clip((a - 0.06) / 0.88, 0, 1)[..., None]
    # background with slow parallax drift
    B = bgs[bgname]
    k = local / max(0.5, e - s)
    bh_, bw_ = B.shape[:2]
    ox = int((bw_ - W) * (0.5 + 0.15 * (k - 0.5))); oy = int((bh_ - H) * 0.45)
    bg = B[oy:oy + H, ox:ox + W]
    # light wrap: blurred bg bleeds into fg edge
    edge = np.clip(a * (1 - a) * 4, 0, 1)
    f = f * (1 - edge * 0.35) + bg * (edge * 0.35)
    comp = f * a + bg * (1 - a)
    # vignette
    yy, xx = np.mgrid[0:H, 0:W]
    comp = comp * (1 - 0.18 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)[..., None] * 0.5)
    g = np.clip((yy / H - 0.58) / 0.42, 0, 1)[..., None]
    comp = comp * (1 - 0.42 * g ** 1.3)
    img = Image.fromarray((np.clip(comp, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    # quick white flash on background change
    if si > 0 and SEGS[si - 1][2] != bgname and local < 0.12:
        fl = Image.new('RGBA', (W, H), (255, 255, 255, int(110 * (1 - local / 0.12))))
        img = Image.alpha_composite(img, fl)
    img = Image.alpha_composite(img, caption_layer(to))
    img = Image.alpha_composite(img, brand_layer(to))
    return img.convert('RGB')


if __name__ == '__main__':
    out = sys.argv[1]
    if '--preview' in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]
        for t_ in ts:
            render(t_).save(out.replace('.mp4', f'_{t_:05.2f}.jpg'), quality=90)
        print('timeline', [round(o, 2) for o in offs], 'total', round(t, 2))
        sys.exit()
    n = int(TOTAL * FPS)
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(np.asarray(render(i / FPS)).tobytes())
        if i % 60 == 0: print('frame', i, '/', n, flush=True)
    enc.stdin.close(); enc.wait()
    print('done', n, 'frames; segment starts', [round(o, 2) for o in offs])
