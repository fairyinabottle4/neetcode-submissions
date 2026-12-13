class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        adjList = {}
        visited = set()
        for i in range(n):
            adjList[i] = []
        for src, dest in edges:
            adjList[src].append(dest)
            adjList[dest].append(src)       

        def dfs(graph, start, parent):

            if start in visited:
                return False

            visited.add(start)

            for neighbor in graph[start]:
                if neighbor == parent:
                    continue
                if neighbor in visited:
                    return False
                if neighbor not in visited:
                    if not dfs(graph, neighbor, start):
                        return False
                
            return True

        noCycles = dfs(adjList, 0, -1)
        oneConnComponent = len(visited) == n
        return (noCycles and oneConnComponent)
        