import sys, subprocess, numpy as np, onnxruntime as ort
src, out_a, out_f = sys.argv[1:4]
W,H=624,1112
sess=ort.InferenceSession('/tmp/claude-0/s/885751222130/scratchpad/models/rvm.onnx',providers=['CPUExecutionProvider'])
dec=subprocess.Popen(['ffmpeg','-loglevel','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
fps='359/12'
ea=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','ffv1',out_a],stdin=subprocess.PIPE)
ef=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',fps,'-i','-','-c:v','ffv1',out_f],stdin=subprocess.PIPE)
rec=[np.zeros([1,1,1,1],np.float32)]*4
dr=np.array([0.5],np.float32)
n=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    img=np.frombuffer(b,np.uint8).reshape(H,W,3)
    x=(img.astype(np.float32)/255).transpose(2,0,1)[None]
    fgr,pha,*rec=sess.run(None,{'src':x,'r1i':rec[0],'r2i':rec[1],'r3i':rec[2],'r4i':rec[3],'downsample_ratio':dr})
    a=(pha[0,0]*255).clip(0,255).astype(np.uint8)
    f=(fgr[0].transpose(1,2,0)*255).clip(0,255).astype(np.uint8)
    ea.stdin.write(a.tobytes()); ef.stdin.write(f.tobytes()); n+=1
ea.stdin.close(); ef.stdin.close(); ea.wait(); ef.wait()
print('frames',n)
