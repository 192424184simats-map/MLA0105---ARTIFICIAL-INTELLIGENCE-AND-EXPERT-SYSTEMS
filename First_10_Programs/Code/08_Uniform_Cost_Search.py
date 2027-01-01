# Experiment 8: Uniform Cost Search in a weighted graph
import heapq

def uniform_cost_search(graph, start, goal):
    frontier = [(0, start, [start])]
    best_cost = {start: 0}
    while frontier:
        cost, node, path = heapq.heappop(frontier)
        if node == goal:
            return cost, path
        if cost > best_cost.get(node, float("inf")):
            continue
        for neighbor, weight in graph.get(node, []):
            new_cost = cost + weight
            if new_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_cost
                heapq.heappush(frontier, (new_cost, neighbor, path + [neighbor]))
    return None, None

if __name__ == "__main__":
    graph = {"A":[("B",4),("C",1)], "B":[("D",1)],
             "C":[("B",2),("D",5)], "D":[]}
    cost, path = uniform_cost_search(graph, "A", "D")
    print("UNIFORM COST SEARCH")
    print("Optimal route:", " -> ".join(path))
    print("Total path cost:", cost)
