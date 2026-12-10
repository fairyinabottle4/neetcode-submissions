"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        nodes = {}

        def dfs(start):
            if start in nodes:
                return nodes[start]
            
            clone = Node(start.val)
            nodes[start] = clone

            for neighbor in start.neighbors:
                clone.neighbors.append(dfs(neighbor))
            return clone
        
        return dfs(node) if node else None
        