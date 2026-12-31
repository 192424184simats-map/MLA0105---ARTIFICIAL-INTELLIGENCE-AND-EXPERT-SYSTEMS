# Program 10: A Star Search
import heapq
graph = {"A":[("B",1),("C",4)],"B":[("C",2),("D",5)],"C":[("D",1)],"D":[]}
h = {"A":3,"B":2,"C":1,"D":0}
def astar(start, goal):
    pq=[(h[start],0,start,[start])]; best={}
    while pq:
        _,cost,node,path=heapq.heappop(pq)
        if node == goal: return cost,path
        if node in best and best[node] <= cost: continue
        best[node]=cost
        for nxt,w in graph[node]:
            nc=cost+w; heapq.heappush(pq,(nc+h[nxt],nc,nxt,path+[nxt]))
cost,path=astar("A","D")
print("Optimal path:", " -> ".join(path))
print("Total cost:", cost)
