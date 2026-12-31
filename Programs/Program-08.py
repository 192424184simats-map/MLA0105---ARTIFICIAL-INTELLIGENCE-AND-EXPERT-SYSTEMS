import heapq

graph = {"A":[("B",4),("C",2)], "B":[("D",5),("E",10)],
         "C":[("B",1),("D",8)], "D":[("E",2)], "E":[]}

def uniform_cost_search(graph, start, goal):
    pq = [(0, start, [start])]
    best = {}
    while pq:
        cost, node, path = heapq.heappop(pq)
        if node in best and best[node] <= cost:
            continue
        best[node] = cost
        if node == goal:
            return path, cost
        for nxt, weight in graph[node]:
            heapq.heappush(pq, (cost+weight, nxt, path+[nxt]))

path, cost = uniform_cost_search(graph, "A", "E")
print("UNIFORM-COST SEARCH")
print("Route:", " -> ".join(path))
print("Total cost:", cost)
