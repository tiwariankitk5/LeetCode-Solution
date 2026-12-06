from collections import defaultdict
from typing import List


class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        in_deg = defaultdict(int)
        out_deg = defaultdict(int)

        # Build the directed graph and track degrees
        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        # Find the start node: out_deg - in_deg == 1, or fallback to any node
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        # Hierholzer's algorithm using an explicit stack
        stack = [start_node]
        path = []

        while stack:
            curr = stack[-1]
            if adj[curr]:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        # Reverse post-order traversal to get the forward Eulerian path
        path.reverse()

        # Reconstruct pairs from consecutive nodes in the path
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]