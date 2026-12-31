import heapq

graph = {"A":["B","C"], "B":["D","E"], "C":["F"],
         "D":[], "E":["F"], "F":[]}
heuristic = {"A":7, "B":4, "C":2, "D":5, "E":1, "F":0}

def greedy_best_first(start, goal):
    frontier = [(heuristic[start], start, [start])]
    visited = set()
    while frontier:
        _, node, path = heapq.heappop(frontier)
        if node == goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        for nxt in graph[node]:
            if nxt not in visited:
                heapq.heappush(frontier, (heuristic[nxt], nxt, path+[nxt]))

path = greedy_best_first("A", "F")
print("GREEDY BEST-FIRST SEARCH")
print("Route:", " -> ".join(path))
print("Heuristic values:", [heuristic[n] for n in path])
