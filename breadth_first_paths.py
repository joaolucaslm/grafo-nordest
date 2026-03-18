"""
Breadth First Search Path Finding
Run breadth first search on an undirected graph.
Runs in O(E + V) time.
"""

from stack import Stack
from queue import Queue


class BreadthFirstPaths:
    """BFS que rastreia caminhos e ordem de visita dos vértices"""

    def __init__(self, G, s):
        self._marked = [False for _ in range(G.V)]
        self.edge_to = [0 for _ in range(G.V)]
        self.s = s
        self.visit_order = []  # Rastreia ordem de visita
        self.bfs(G, s)

    def bfs(self, G, s):
        self._marked[s] = True
        self.visit_order.append(s)
        queue = Queue()
        queue.enqueue(s)
        while not queue.is_empty():
            v = queue.dequeue()
            for w in G.adj[v]:
                if not self._marked[w]:
                    self.edge_to[w] = v
                    self._marked[w] = True
                    self.visit_order.append(w)
                    queue.enqueue(w)

    def has_path_to(self, v):
        return self._marked[v]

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