import sys, cv2, numpy as np, json
sys.path.insert(0,'/tmp/claude-0/s/842192937780/scratchpad/tools')
import grade_lux, grade as g
src, cube = sys.argv[1], sys.argv[2]
im = cv2.imread(src); im = cv2.resize(im, (270, int(270*im.shape[0]/im.shape[1])))
m = g.measure([im]); g.write_cube(cube, m); print(json.dumps(m))
