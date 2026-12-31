from collections import deque

graph = {"A":["B","C"], "B":["A","D","E"], "C":["A","F"],
         "D":["B"], "E":["B","F"], "F":["C","E"]}

def bfs_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path+[nxt]))

path = bfs_path(graph, "A", "F")
print("BFS SHORTEST ROUTE")
print("Path:", " -> ".join(path))
print("Number of edges:", len(path)-1)
