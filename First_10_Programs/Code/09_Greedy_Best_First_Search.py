# Experiment 9: Greedy Best-First Search using heuristic distances
import heapq

def greedy_best_first(graph, heuristic, start, goal):
    frontier = [(heuristic[start], start, [start])]
    visited = set()
    while frontier:
        _, node, path = heapq.heappop(frontier)
        if node == goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(frontier, (heuristic[neighbor], neighbor, path + [neighbor]))
    return None

if __name__ == "__main__":
    graph = {"A":["B","C"], "B":["D","E"], "C":["F"], "D":[],
             "E":["F"], "F":[]}
    h = {"A":7, "B":6, "C":2, "D":5, "E":1, "F":0}
    path = greedy_best_first(graph, h, "A", "F")
    print("GREEDY BEST-FIRST SEARCH")
    print("Route:", " -> ".join(path))
    print("Heuristic values:", h)
