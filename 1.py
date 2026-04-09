def minimax(d, i, m, v, h):
    if d == h:
        return v[i]
    if m:
        return max(minimax(d+1, i*2, False, v, h),
                   minimax(d+1, i*2+1, False, v, h))
    else:
        return min(minimax(d+1, i*2, True, v, h),
                   minimax(d+1, i*2+1, True, v, h))

v = [3, 5, 2, 9, 12, 5, 23, 23]

import math
h = int(math.log2(len(v)))

print(minimax(0, 0, True, v, h))