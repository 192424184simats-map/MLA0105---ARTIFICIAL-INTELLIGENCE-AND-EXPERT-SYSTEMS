# Experiment 5: BFS shortest path in an unweighted graph
from collections import deque

def bfs_shortest_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None

if __name__ == "__main__":
    roads = {"A":["B","C"], "B":["A","D","E"], "C":["A","F"],
             "D":["B"], "E":["B","F"], "F":["C","E"]}
    path = bfs_shortest_path(roads, "A", "F")
    print("BFS SHORTEST PATH")
    print("Road network:", roads)
    print("Path A to F:", " -> ".join(path))
    print("Number of edges:", len(path) - 1)
