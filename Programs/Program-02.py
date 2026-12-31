# Program 02: Water Jug Problem
from collections import deque
def water_jug(a, b, target):
    q = deque([((0, 0), [])]); seen = set()
    while q:
        (x, y), path = q.popleft()
        if (x, y) in seen: continue
        seen.add((x, y)); path += [(x, y)]
        if x == target or y == target: return path
        d = min(x, b-y); e = min(y, a-x)
        states = [(a,y),(x,b),(0,y),(x,0),(x-d,y+d),(x+e,y-e)]
        for s in states:
            if s not in seen: q.append((s,path))
for state in water_jug(4, 3, 2): print(state)
