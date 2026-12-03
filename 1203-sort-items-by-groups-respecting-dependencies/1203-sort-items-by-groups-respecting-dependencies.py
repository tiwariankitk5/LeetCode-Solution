from collections import defaultdict, deque
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    # Step 1: Give each ungrouped item (-1) its own unique group ID
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # Step 2: Build adjacency lists and in-degree counts for both items and groups
    item_graph = defaultdict(list)
    item_indegree = [0] * n

    group_graph = defaultdict(list)
    group_indegree = [0] * group_id

    for curr in range(n):
      for prev in beforeItems[curr]:
        # Item-level dependency
        item_graph[prev].append(curr)
        item_indegree[curr] += 1

        # Group-level dependency (only if items are in different groups)
        if group[prev] != group[curr]:
          group_graph[group[prev]].append(group[curr])
          group_indegree[group[curr]] += 1

    # Step 3: Kahn's Algorithm for topological sorting
    def topological_sort(graph, indegree, total_nodes):
      queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
      order = []

      while queue:
        curr = queue.popleft()
        order.append(curr)
        for nxt in graph[curr]:
          indegree[nxt] -= 1
          if indegree[nxt] == 0:
            queue.append(nxt)

      # If we couldn't visit all nodes, there is a cycle
      return order if len(order) == total_nodes else []

    item_order = topological_sort(item_graph, item_indegree, n)
    group_order = topological_sort(group_graph, group_indegree, group_id)

    if not item_order or not group_order:
      return []

    # Step 4: Group the sorted items together and concatenate in group_order
    items_by_group = defaultdict(list)
    for item in item_order:
      items_by_group[group[item]].append(item)

    result = []
    for grp in group_order:
      result.extend(items_by_group[grp])

    return result