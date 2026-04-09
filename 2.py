def valid(v, c, col, g):
    for i in range(len(g)):
        if g[v][i] == 1 and col[i] == c:
            return False
    return True

def solve(v, col, g, m):
    if v == len(g):
        return True
    for c in range(1, m+1):
        if valid(v, c, col, g):
            col[v] = c
            if solve(v+1, col, g, m):
                return True
            col[v] = 0
    return False

g = [
    [0,1,1,1],
    [1,0,1,0],
    [1,1,0,1],
    [1,0,1,0]
]

n = len(g)

for m in range(1, n+1):
    col = [0]*n
    if solve(0, col, g, m):
        print("Minimum colors:", m)
        print("Colors:", col)
        break