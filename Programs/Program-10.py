import heapq

graph = {"A":[("B",1),("C",4)], "B":[("C",2),("D",5)],
         "C":[("D",1)], "D":[]}
heuristic = {"A":4, "B":3, "C":1, "D":0}

def a_star(start, goal):
    frontier = [(heuristic[start], 0, start, [start])]
    best_cost = {}
    while frontier:
        _, g, node, path = heapq.heappop(frontier)
        if node == goal:
            return path, g
        if node in best_cost and best_cost[node] <= g:
            continue
        best_cost[node] = g
        for nxt, weight in graph[node]:
            new_g = g + weight
            heapq.heappush(frontier, (new_g+heuristic[nxt], new_g,
                                      nxt, path+[nxt]))

path, cost = a_star("A", "D")
print("A* SEARCH")
print("Optimal route:", " -> ".join(path))
print("Total path cost:", cost)
