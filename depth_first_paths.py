"""
Depth First Search Path Finding
Run depth first search on an undirected graph.
Runs in O(E + V) time.
"""
from stack import Stack


class DepthFirstPaths:
    """DFS que rastreia caminhos e ordem de visita dos vértices"""

    def __init__(self, G, s):
        self.marked = [False for _ in range(G.V)]
        self.edge_to = [0 for _ in range(G.V)]
        self.s = s
        self.visit_order = []  # Rastreia ordem de visita
        self.dfs(G, s)

    def dfs(self, G, v):
        self.marked[v] = True
        self.visit_order.append(v)
        for w in G.adj[v]:
            if not self.marked[w]:
                self.edge_to[w] = v
                self.dfs(G, w)

    def has_path_to(self, v):
        return self.marked[v]

    def path_to(self, v):
        if not self.has_path_to(v):
            return None
        path = Stack()
        x = v
        while x != self.s:
            path.push(x)
            x = self.edge_to[x]
        path.push(self.s)
        return path

    def count_reachable(self):
        """Retorna quantidade de vértices alcançáveis"""
        return sum(1 for marked in self.marked if marked)