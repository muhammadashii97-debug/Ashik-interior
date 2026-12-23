import sys, subprocess, cv2, numpy as np
sys.path.insert(0, sys.path[0])
from propagate import read_frames
src, refclip, reft, srct, mix, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
fr, fps = read_frames(src)
rf, rfps = read_frames(refclip)
R = cv2.cvtColor(rf[int(reft*rfps)], cv2.COLOR_BGR2LAB).astype(np.float32)
S = cv2.cvtColor(fr[int(srct*fps)], cv2.COLOR_BGR2LAB).astype(np.float32)
rm, rs = R.reshape(-1,3).mean(0), R.reshape(-1,3).std(0)
sm, ss = S.reshape(-1,3).mean(0), S.reshape(-1,3).std(0)
# keep lightness mostly as is; move colour (a,b) fully
gain = np.array([1.0, rs[1]/ss[1], rs[2]/ss[2]]); off = np.array([0.0, rm[1], rm[2]]); smu = np.array([0.0, sm[1], sm[2]])
h, w = fr[0].shape[:2]
p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-i',src,'-map','0:v','-map','1:a?','-shortest',
  '-vf','scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','slow',
  '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-movflags','+faststart',out], stdin=subprocess.PIPE)
for f in fr:
    L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
    T = (L - smu)*gain + off
    T = L*(1-mix) + T*mix
    p.stdin.write(cv2.cvtColor(np.clip(T,0,255).astype(np.uint8), cv2.COLOR_LAB2BGR).tobytes())
p.stdin.close(); p.wait(); print(out, 'gain', gain, 'src ab', sm[1:], 'ref ab', rm[1:])
