import torch, cv2, numpy as np, os
torch.set_num_threads(4)
_M = None
def model():
    global _M
    if _M is None:
        _M = torch.jit.load(os.path.join(os.path.dirname(__file__), '..', 'models', 'big-lama.pt'), map_location='cpu').eval()
    return _M

def inpaint(img, mask, margin=128, maxside=1024):
    """img: BGR uint8, mask: uint8 0/255. Inpaints the bbox of the mask (plus margin)."""
    ys, xs = np.where(mask > 0)
    if len(xs) == 0: return img.copy()
    H, W = mask.shape
    x0, x1 = max(0, xs.min()-margin), min(W, xs.max()+margin+1)
    y0, y1 = max(0, ys.min()-margin), min(H, ys.max()+margin+1)
    crop = img[y0:y1, x0:x1]; mc = mask[y0:y1, x0:x1]
    h, w = crop.shape[:2]
    s = min(1.0, maxside / max(h, w))
    if s < 1:
        c2 = cv2.resize(crop, (int(w*s), int(h*s)), interpolation=cv2.INTER_AREA)
        m2 = cv2.resize(mc, (int(w*s), int(h*s)), interpolation=cv2.INTER_NEAREST)
    else:
        c2, m2 = crop, mc
    h2, w2 = c2.shape[:2]
    ph, pw = (8 - h2 % 8) % 8, (8 - w2 % 8) % 8
    c3 = cv2.copyMakeBorder(c2, 0, ph, 0, pw, cv2.BORDER_REFLECT)
    m3 = cv2.copyMakeBorder(m2, 0, ph, 0, pw, cv2.BORDER_REFLECT)
    t = torch.from_numpy(cv2.cvtColor(c3, cv2.COLOR_BGR2RGB)).permute(2,0,1)[None].float()/255
    tm = (torch.from_numpy(m3)[None,None].float() > 127).float()
    with torch.no_grad():
        out = model()(t, tm)[0].permute(1,2,0).numpy()
    out = np.clip(out*255, 0, 255).astype(np.uint8)[:h2, :w2]
    out = cv2.cvtColor(out, cv2.COLOR_RGB2BGR)
    if s < 1:
        out = cv2.resize(out, (w, h), interpolation=cv2.INTER_CUBIC)
    res = img.copy()
    region = res[y0:y1, x0:x1]
    mm = (cv2.GaussianBlur((mc > 127).astype(np.float32), (0,0), 2) )[..., None]
    mm = np.clip(mm*1.5, 0, 1)
    region[:] = (out*mm + region*(1-mm)).astype(np.uint8)
    return res

def make_mask(shape, shapes, dilate=9):
    m = np.zeros(shape[:2], np.uint8)
    for s in shapes:
        if s[0] == 'rect':
            _, x0, y0, x1, y1 = s; cv2.rectangle(m, (x0, y0), (x1, y1), 255, -1)
        elif s[0] == 'poly':
            cv2.fillPoly(m, [np.array(s[1], np.int32)], 255)
        elif s[0] == 'line':
            _, pts, th = s; cv2.polylines(m, [np.array(pts, np.int32)], False, 255, th)
    if dilate: m = cv2.dilate(m, np.ones((dilate, dilate), np.uint8))
    return m
