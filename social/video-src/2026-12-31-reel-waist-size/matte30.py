import sys, subprocess, numpy as np, onnxruntime as ort
src, out_a = sys.argv[1:3]
W, H = 1080, 1920
sess = ort.InferenceSession('/tmp/claude-0/s/885751222130/scratchpad/models/rvm.onnx', providers=['CPUExecutionProvider'])
dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', src, '-vf', f'fps=30,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
ea = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'ffv1', out_a], stdin=subprocess.PIPE)
rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
dr = np.array([0.25], np.float32); n = 0
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    x = (np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32) / 255).transpose(2, 0, 1)[None]
    fgr, pha, *rec = sess.run(None, {'src': x, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
    ea.stdin.write((pha[0, 0] * 255).clip(0, 255).astype(np.uint8).tobytes()); n += 1
ea.stdin.close(); ea.wait(); print('frames', n)
