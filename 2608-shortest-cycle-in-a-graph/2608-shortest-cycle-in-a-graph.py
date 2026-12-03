from collections import deque
from typing import List


class Solution:

  def findShortestCycle(self, n: int, edges: List[List[int]]) -> int:
    # Build adjacency list
    adj = [[] for _ in range(n)]
    for u, v in edges:
      adj[u].append(v)
      adj[v].append(u)

    shortest = float('inf')

    # Run BFS starting from each node
    for start in range(n):
      dist = [-1] * n
      parent = [-1] * n

      dist[start] = 0
      queue = deque([start])

      while queue:
        u = queue.popleft()

        for v in adj[u]:
          if dist[v] == -1:
            # First time visiting v
            dist[v] = dist[u] + 1
            parent[v] = u
            queue.append(v)
          elif parent[u] != v:
            # Found a back/cross edge forming a cycle
            shortest = min(shortest, dist[u] + dist[v] + 1)

    return shortest if shortest != float('inf') else -1