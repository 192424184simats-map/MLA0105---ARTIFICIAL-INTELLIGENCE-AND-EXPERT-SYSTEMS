# Program 08: Uniform Cost Search
import heapq
graph = {"A":[("B",1),("C",4)],"B":[("C",2),("D",5)],"C":[("D",1)],"D":[]}
def ucs(start, goal):
    pq=[(0,start,[start])]; best={}
    while pq:
        cost,node,path=heapq.heappop(pq)
        if node in best and best[node] <= cost: continue
        best[node]=cost
        if node == goal: return cost,path
        for nxt,w in graph[node]: heapq.heappush(pq,(cost+w,nxt,path+[nxt]))
cost,path=ucs("A","D")
print("Path:", " -> ".join(path))
print("Total cost:", cost)
