"""Clean a static object out of a moving-camera clip.
Clean the reference frame once with LaMa, then warp the clean patch into every frame
with a local homography (per mask group), colour-matched to each frame's ring."""
import sys, json, subprocess, cv2, numpy as np
sys.path.insert(0, sys.path[0])
from lama import inpaint, make_mask

def read_frames(path):
    import json as _j
    info = _j.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate','-of','json',path]))['streams'][0]
    w, h = info['width'], info['height']; n, d = map(int, info['r_frame_rate'].split('/')); fps = n/d
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',path,'-vf','scale=in_color_matrix=bt709:in_range=tv:out_range=pc','-f','rawvideo','-pix_fmt','bgr24','-'])
    arr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    return [a.copy() for a in arr], fps

sift = cv2.SIFT_create(4000)
bf = cv2.BFMatcher(cv2.NORM_L2)

def homog(ref_g, roi_mask, cur_g, prevH):
    k1, d1 = sift.detectAndCompute(ref_g, roi_mask)
    # search the current frame in the roi warped by previous H (expanded)
    k2, d2 = sift.detectAndCompute(cur_g, None)
    if d1 is None or d2 is None or len(k1) < 8 or len(k2) < 8: return None, 0
    ms = bf.knnMatch(d1, d2, k=2)
    good = [m for m, n in (x for x in ms if len(x) == 2) if m.distance < 0.8*n.distance]
    if len(good) < 10: return None, len(good)
    p1 = np.float32([k1[m.queryIdx].pt for m in good]); p2 = np.float32([k2[m.trainIdx].pt for m in good])
    H, inl = cv2.findHomography(p1, p2, cv2.RANSAC, 3.0)
    if H is None: return None, 0
    return H, int(inl.sum())

def run(cfg):
    frames, fps = read_frames(cfg['src'])
    a = int(round(cfg.get('ss', 0)*fps)); b = int(round(cfg.get('to', len(frames)/fps)*fps))
    frames = frames[a:b]
    ri = int(round(cfg['ref']*fps)) - a
    ref = frames[ri]; Hh, Ww = ref.shape[:2]
    refg = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
    groups = []
    full = np.zeros((Hh, Ww), np.uint8)
    for g in cfg['groups']:
        m = make_mask(ref.shape, g['shapes'], g.get('dilate', 11)); full |= m
        r = g.get('roi', 401)
        if r < 0: roi = np.full((Hh, Ww), 255, np.uint8)
        else: roi = cv2.dilate(m, np.ones((r, r), np.uint8))
        roi[cv2.dilate(m, np.ones((31,31),np.uint8)) > 0] = 0
        n, lab = cv2.connectedComponents((m > 0).astype(np.uint8))
        for k in range(1, n):
            groups.append(((lab == k).astype(np.uint8)*255, roi))
    clean = inpaint(ref, full)
    cv2.imwrite(cfg['out'].replace('.mp4', '_refclean.png'), clean)
    diff = (clean.astype(np.int16) - ref.astype(np.int16))
    out = []; log = []
    grays = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in frames]
    excl = cv2.dilate(full, np.ones((31,31),np.uint8))
    def pair(ga, gb, ma):
        H, n = homog(ga, ma, gb, None); return H, n
    # chain homographies outward from the reference frame
    Hs = [None]*len(frames); Hs[ri] = np.eye(3)
    for step in (1, -1):
        i = ri
        while 0 <= i+step < len(frames):
            j = i+step
            ma = cv2.bitwise_not(cv2.warpPerspective(excl, Hs[i], (Ww, Hh)))
            Hd, n = pair(grays[i], grays[j], ma)
            if Hd is None or n < cfg.get('min_inl', 25):
                Hd = np.eye(3); log.append((j, 'hold', n))
            Hs[j] = Hd @ Hs[i]; i = j
    for i, f in enumerate(frames):
        H = Hs[i]; res = f.astype(np.float32)
        for gi, (m, roi) in enumerate(groups):
            wm = cv2.warpPerspective(m, H, (Ww, Hh), flags=cv2.INTER_LINEAR)
            if wm.max() == 0: continue
            wclean = cv2.warpPerspective(clean, H, (Ww, Hh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            wref = cv2.warpPerspective(ref, H, (Ww, Hh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
            ring = cv2.dilate(wm, np.ones((41, 41), np.uint8)); ring[wm > 0] = 0
            sel = ring > 0
            off = (f.astype(np.float32)[sel].mean(0) - wref[sel].mean(0)) if sel.sum() > 50 else 0
            alpha = cv2.GaussianBlur((wm > 127).astype(np.float32), (0, 0), cfg.get('feather', 3))[..., None]
            alpha = np.clip(alpha*1.6, 0, 1)
            patch = np.clip(wclean + off, 0, 255)
            res = patch*alpha + res*(1-alpha)
        out.append(np.clip(res, 0, 255).astype(np.uint8))
    h, w = out[0].shape[:2]
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-',
                          '-ss', str(cfg.get('ss', 0)), '-i', cfg['src'], '-map', '0:v', '-map', '1:a?', '-shortest',
                          '-vf', cfg.get('post_vf', 'null') + ',scale=out_color_matrix=bt709:in_range=pc:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-movflags', '+faststart', cfg['out']],
                         stdin=subprocess.PIPE)
    for o in out: p.stdin.write(o.tobytes())
    p.stdin.close(); p.wait()
    print(cfg['out'], len(out), 'frames; held:', len(log), log[:8])

if __name__ == '__main__':
    run(json.load(open(sys.argv[1])))
