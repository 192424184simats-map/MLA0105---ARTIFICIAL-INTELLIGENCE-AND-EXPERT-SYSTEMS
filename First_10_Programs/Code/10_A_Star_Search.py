# Experiment 10: A* Search using path cost + heuristic
import heapq

def a_star(graph, heuristic, start, goal):
    frontier = [(heuristic[start], 0, start, [start])]
    best_g = {start: 0}
    while frontier:
        _, cost, node, path = heapq.heappop(frontier)
        if node == goal:
            return cost, path
        if cost != best_g.get(node):
            continue
        for neighbor, weight in graph.get(node, []):
            new_cost = cost + weight
            if new_cost < best_g.get(neighbor, float("inf")):
                best_g[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]
                heapq.heappush(frontier, (priority, new_cost, neighbor, path + [neighbor]))
    return None, None

if __name__ == "__main__":
    graph = {"A":[("B",1),("C",4)], "B":[("C",2),("D",5)],
             "C":[("D",1)], "D":[]}
    h = {"A":4, "B":3, "C":1, "D":0}
    cost, path = a_star(graph, h, "A", "D")
    print("A* SEARCH")
    print("Optimal route:", " -> ".join(path))
    print("Total path cost:", cost)
