from collections import defaultdict

class Graph:
  def __init__(self, directed: bool = False):
    self.directed = directed
    self.adj = defaultdict(list)
    
  def add_edge(self, u, v):
    self.adj[u].append(v)
    if not self.directed:
      self.adj[v].append(u)
      
  
  def display(self):
    for vertex, neighbors in self.adj.items():
      print(f"{vertex} -> {neighbors}")
      
      
      
if __name__ == "__main__":
  g = Graph(directed=False)
  edges = [(0, 1), (0, 2), (1, 3), (2, 4)]
  for u,v in edges:
    g.add_edge(u, v)
  
  print("Undirected Adjacency List:")
  g.display()
   
    
    