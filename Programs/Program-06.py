graph = {"A":["B","C"], "B":["D","E"], "C":["F"],
         "D":[], "E":["F"], "F":[]}

def dfs(graph, start, visited=None):
    if visited is None:
        visited = []
    visited.append(start)
    for nxt in graph[start]:
        if nxt not in visited:
            dfs(graph, nxt, visited)
    return visited

print("DFS TRAVERSAL")
print("Visit order:", " -> ".join(dfs(graph, "A")))
