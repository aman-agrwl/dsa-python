# from collections import defaultdict

class Graph:
  def __init__(self, num_vertices: int, directed: bool = False):
    self.n = num_vertices
    self.directed = directed
    self.adj = [[0]*self.n for _ in range(self.n)]
    
  def add_edge(self, u:int, v:int):
    if 0 <= u < self.n and 0 <= v < self.n:
      self.adj[u][v] = 1
      if not self.directed:
        self.adj[v][u] = 1
        
  def has_edge(self, u: int, v: int):
    return self.adj[u, v] ==1
      
  
  def display(self):
    for i in range (self.n):
      print(f"Row {i}: {self.adj[i]}")
      
      
      
if __name__ == "__main__":
  g = Graph(num_vertices=5, directed=False)
  edges = [(0, 1), (0, 2), (1, 3), (2, 4)]
  for u,v in edges:
    g.add_edge(u, v)
  
  print("Undirected Adjacency Matrix:")
  g.display()
   
    
    