"""Experiment 5: Breadth First Search"""
from collections import deque

graph = {"A": ["B", "C"], "B": ["D", "E"],
         "C": ["F"], "D": [], "E": ["F"], "F": []}

def bfs(start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

print("Shortest path:", " -> ".join(bfs("A", "F")))
