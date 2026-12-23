"""Video 2: overlay captions, brand pill, AI label and CTA on the Higgsfield avatar clip (upscaled to 1080x1920)."""
import sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 24
SRC = '/tmp/claude-0/s/885751222130/scratchpad/v1/gen/avatar_raw.mp4'
LOGO = '/home/user/vk_dietclub/brand/logo/dietclub-logo-800.png'
fB = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', 92)
fH = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 34)
fS = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 28)
fC = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', 50)
AMBER, DEEP = (244, 168, 58), (13, 59, 44)
logo = Image.open(LOGO).convert('RGBA').resize((70, 70), Image.LANCZOS)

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
CTA = 13.25


def ease(x):
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3


def overlay(t):
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for li, (st, en) in enumerate(line_t):
        if st <= t < en:
            ln = LINES[li]; texts = [WORDS[i][0].upper() for i in ln]; sp = 26
            wd = [d.textlength(x, font=fB) for x in texts]
            rows, cur, cw = [], [], 0
            for k, w in enumerate(wd):
                if cur and cw + sp + w > W - 120: rows.append(cur); cur, cw = [], 0
                cur.append(k); cw += (sp if len(cur) > 1 else 0) + w
            rows.append(cur)
            pop = ease((t - st) / 0.12)
            y0 = int(H * 0.70) - (len(rows) - 1) * 56
            for r, row in enumerate(rows):
                rw = sum(wd[k] for k in row) + sp * (len(row) - 1); x = (W - rw) / 2
                y = y0 + r * 112 + int((1 - pop) * 22)
                for k in row:
                    i = ln[k]; act = WORDS[i][1] <= t; hi = len(WORDS[i]) > 2
                    col = AMBER if (hi and act) else (255, 255, 255); a = 255 if act else 150
                    d.text((x, y), texts[k], font=fB, fill=col + (a,), stroke_width=9, stroke_fill=(10, 25, 20, int(a * .95)))
                    x += wd[k] + sp
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(10))
    S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); S.putalpha(sh.point(lambda v: int(v * .55)))
    L = Image.alpha_composite(S, L); d = ImageDraw.Draw(L)
    a = ease(t / 0.4)
    pill = Image.new('RGBA', (370, 84), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((0, 0, 369, 83), radius=42, fill=(253, 248, 238, int(235 * a)))
    pill.alpha_composite(logo, (8, 7)); pd.text((92, 22), "@vkdietclub", font=fH, fill=DEEP + (int(255 * a),))
    L.alpha_composite(pill, (44, 70))
    # honest AI label (top-right)
    lab = "AI avatar"; lw = d.textlength(lab, font=fS)
    d.rounded_rectangle((W - 44 - lw - 36, 86, W - 44, 136), radius=25, fill=(0, 0, 0, int(140 * a)))
    d.text((W - 44 - lw - 18, 95), lab, font=fS, fill=(255, 255, 255, int(235 * a)))
    if t >= CTA:
        k = ease((t - CTA) / 0.35); bw, bh = 560, 116; bx = (W - bw) // 2; by = int(H * 0.865) + int((1 - k) * 80)
        btn = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(btn)
        bd.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=58, fill=AMBER + (int(255 * k),))
        tx = "+  FOLLOW DIETCLUB"; tw = bd.textlength(tx, font=fC)
        bd.text(((bw - tw) / 2, 28), tx, font=fC, fill=DEEP + (int(255 * k),))
        if k >= 1:
            p = 1 + 0.04 * np.sin((t - CTA) * 9); btn = btn.resize((int(bw * p), int(bh * p)), Image.LANCZOS)
            bx -= (btn.width - bw) // 2; by -= (btn.height - bh) // 2
        L.alpha_composite(btn, (bx, by))
    return L


yy = np.mgrid[0:H, 0:W][0]
grad = (1 - 0.40 * np.clip((yy / H - 0.58) / 0.42, 0, 1) ** 1.3)[..., None]

dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', SRC, '-vf', 'scale=1080:1920:flags=lanczos,unsharp=5:5:0.6',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                        '-i', SRC, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                        '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(TOTAL),
                        '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
i = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3 or i >= TOTAL * FPS: break
    fr = (np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32) * grad).astype(np.uint8)
    img = Image.alpha_composite(Image.fromarray(fr).convert('RGBA'), overlay(i / FPS)).convert('RGB')
    enc.stdin.write(img.tobytes()); i += 1
enc.stdin.close(); enc.wait(); print('frames', i)
