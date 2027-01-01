import re, numpy as np
src = open('reel2.py').read().split('\n')
A = [(0.00,0.00),(0.86,0.84),(1.16,1.14),(2.42,1.70),(2.88,1.84),(4.36,3.18),(4.58,3.46),(5.36,4.64),(6.64,6.06),(6.84,6.34),
     (8.08,7.48),(8.42,7.76),(8.98,8.06),(9.38,8.42),(9.92,9.24),(11.34,10.70),(12.44,11.80),(12.64,12.06),(13.50,13.08),
     (14.04,13.64),(14.56,14.24),(15.54,15.26),(16.12,16.06),(16.96,17.02),(18.42,18.48),(19.22,19.10),(19.86,20.12),
     (20.10,21.26),(20.92,21.58),(22.66,22.46),(23.34,23.32),(23.68,23.70),(24.38,24.52),(24.70,24.92),(25.92,26.06),
     (26.64,26.66),(26.92,27.04),(27.48,27.56),(28.06,28.16),(28.32,28.45),(31.0,31.13)]
xo, xn = zip(*A)
T = lambda v: float(np.interp(v, xo, xn))
MAP_LINES = set([44, 46, 47, 91, 92, 93, 190, 202, 205] + list(range(210, 218)) + list(range(225, 234)) + list(range(237, 244))
                + list(range(252, 268)) + [280, 281, 283, 284, 285, 286, 290, 299, 300, 301, 302, 351] + list(range(411, 418)))
SKIP = {'1.05', '1.20', '1.001', '0.84', '1.14', '1.08', '2.01', '0.85', '0.80'}
num = re.compile(r'(?<![\w.])(\d+\.\d{1,3})(?![\d])')
def sub(m):
    s = m.group(1)
    if s in SKIP or float(s) < 0.8: return s
    return f'{T(float(s)):.2f}'
out = []
for i, line in enumerate(src, 1):
    if i in MAP_LINES: line = num.sub(sub, line)
    out.append(line)
s = '\n'.join(out)
# words / chunks for take A
w0 = s.index('WORDS = ['); w1 = s.index('CHUNKS = [')
W = [(0.00,"Your"),(0.36,"weight"),(0.62,"is"),(0.84,"*normal?*"),(1.14,"But"),(1.70,"your"),(1.84,"*belt*"),(2.22,"is"),
     (2.48,"telling"),(2.68,"a"),(2.84,"very"),(3.18,"*different*"),(3.46,"story"),(4.40,"We"),(4.64,"Indians"),(4.98,"store"),
     (5.28,"fat"),(5.56,"around"),(5.88,"the"),(6.06,"*belly*"),(6.34,"even"),(7.12,"when"),(7.34,"the"),(7.48,"*scale*"),
     (7.76,"looks"),(8.06,"fine"),(8.42,"And"),(9.10,"that"),(9.24,"belly"),(9.50,"fat?"),(9.82,"It's"),(10.36,"linked"),
     (10.52,"to"),(10.70,"*diabetes*"),(11.02,"and"),(11.80,"*heart*"),(12.06,"*disease*"),(13.08,"So"),(13.26,"grab"),
     (13.50,"a"),(13.64,"*tape*"),(14.24,"Measure"),(14.58,"at"),(14.90,"your"),(15.04,"*belly*"),(15.26,"*button*"),
     (16.06,"Men:"),(16.34,"stay"),(16.76,"below"),(17.02,"*90*"),(17.42,"*cm*"),(18.48,"Women:"),(18.68,"below"),(19.10,"*80*"),
     (19.40,"*cm*"),(20.12,"Remember"),(20.46,"this\u2026"),(21.26,"*Weight*"),(21.58,"lies"),(22.46,"*Fat*"),(22.74,"*%*"),
     (23.32,"tells"),(23.70,"and"),(24.38,"your"),(24.52,"*waist*"),(24.92,"warns"),(26.06,"Measure"),(26.40,"yours"),
     (26.66,"*today*"),(27.04,"and"),(27.56,"follow"),(27.84,"*DietClub*")]
ST = [0.00, 1.14, 2.22, 4.40, 6.34, 8.42, 10.70, 13.08, 14.24, 16.06, 18.48, 20.12, 21.26, 22.46, 23.70, 26.06, 27.04]
blk = ('WORDS = ' + repr(W) + '\nSTARTS = ' + repr(ST) +
       '\nBREAKS = [[w[0] for w in WORDS].index(x) for x in STARTS] + [len(WORDS)]\n')
s = s[:w0] + blk + s[w1:]
kb0, kb1 = T(13.40), T(19.75)
s = s.replace('ease((t - 13.4) / 6.3)', f'ease((t - {kb0:.2f}) / {kb1 - kb0:.2f})')
s = s.replace("FPS, TOTAL = 30, 30.0", "FPS, TOTAL = 30, 30.5")
s = s.replace("AV = G + 'avatar_ls.mp4' if '--magi' not in sys.argv else G + 'avatar.mp4'", "AV = G + 'avatar_in.mp4'")
s = s.replace("ALPHA = G + 'alpha_ls.mkv' if '--magi' not in sys.argv else G + 'alpha_magi.mkv'", "ALPHA = G + 'alpha_in.mkv'")
s = s.replace("VOICE = G + 'voice_final.wav'", "VOICE = G + 'voiceIN_final.wav'")
s = s.replace('np.sin((t - ' , 'np.sin((t - ')
open('reel3.py', 'w').write(s)
print('SC', T(2.38), T(5.10), T(9.38), T(13.40), T(19.75), T(25.85), T(28.55))
