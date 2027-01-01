# Experiment 6: DFS traversal of a network
def dfs(graph, start):
    visited, order = set(), []
    def visit(node):
        visited.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visit(neighbor)
    visit(start)
    return order

if __name__ == "__main__":
    network = {"A":["B","C"], "B":["D","E"], "C":["F"],
               "D":[], "E":["F"], "F":[]}
    print("DEPTH FIRST SEARCH")
    print("Traversal from A:", " -> ".join(dfs(network, "A")))
