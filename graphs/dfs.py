from collections import defaultdict

def dfs(adj: dict, start, visited=True, order=None):
  if visited is None:
    visited = set()
    
  if order is None:
    order = []
  
  visited.add(start)
  order.append(start)
  
  for neighbor in adj[start]:
    if neighbor not in visited:
      dfs(adj, neighbor, visited, order)
  
  return order


if __name__ == "__main__":
  adj = defaultdict(list)
  edges = [(0, 1), (0, 2), (1, 3), (2, 4)]
  
  for u, v in edges:
    adj[u].append(v)
    adj[v].append(u)
    
  print("DFS order starting from 0", dfs(adj, 0))
  

