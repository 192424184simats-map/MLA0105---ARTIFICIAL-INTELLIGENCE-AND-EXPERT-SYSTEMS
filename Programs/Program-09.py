# Program 09: Greedy Best First Search
import heapq
graph = {"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
h = {"A":5,"B":4,"C":2,"D":5,"E":1,"F":0}
def greedy(start, goal):
    pq=[(h[start],start,[start])]; visited=set()
    while pq:
        _,node,path=heapq.heappop(pq)
        if node == goal: return path
        if node in visited: continue
        visited.add(node)
        for nxt in graph[node]:
            if nxt not in visited: heapq.heappush(pq,(h[nxt],nxt,path+[nxt]))
print("Route:", " -> ".join(greedy("A","F")))
