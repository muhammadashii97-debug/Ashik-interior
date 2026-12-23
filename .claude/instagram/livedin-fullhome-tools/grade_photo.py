import sys, cv2, numpy as np
sys.path.insert(0, sys.path[0])
from grade import measure, transform, lab, bgr, write_cube, TARGET
if sys.argv[1] == 'master':
    write_cube(sys.argv[2], dict(a=TARGET['neutral_a'], b=TARGET['neutral_b'], p1=TARGET['black'], p50=TARGET['mid'], p99=TARGET['white'])); sys.exit()
for p in sys.argv[1:]:
    img = cv2.imread(p)
    m = measure([cv2.resize(img, (270, int(270*img.shape[0]/img.shape[1])))])
    out = (bgr(transform(lab(img.astype(np.float32)/255), m))*255).astype(np.uint8)
    out = cv2.addWeighted(out, 1.35, cv2.GaussianBlur(out, (0,0), 2.0), -0.35, 0)   # sharpen
    cv2.imwrite(p.replace('-clean.jpg', '-graded.jpg'), out, [cv2.IMWRITE_JPEG_QUALITY, 95]); print(p, m)
