"""Experiment 2: Water Jug Problem using BFS"""
from collections import deque

def water_jug(a, b, target):
    q = deque([((0, 0), [])])
    seen = set()
    while q:
        (x, y), path = q.popleft()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        path = path + [(x, y)]
        if x == target or y == target:
            return path
        states = [(a, y), (x, b), (0, y), (x, 0),
                  (x-min(x, b-y), y+min(x, b-y)),
                  (x+min(y, a-x), y-min(y, a-x))]
        for state in states:
            if state not in seen:
                q.append((state, path))

for state in water_jug(4, 3, 2):
    print(state)
