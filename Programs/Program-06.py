# Program 06: Depth First Search
graph = {"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":[],"F":[]}
def dfs(node, visited):
    if node in visited: return
    visited.add(node); print(node, end=" ")
    for nxt in graph[node]: dfs(nxt, visited)
print("DFS traversal:")
dfs("A", set())
print()
