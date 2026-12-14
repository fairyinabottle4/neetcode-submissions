class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = defaultdict(list)
        numConnComponents = 0

        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)
        
        visited = set()

        def dfs(graph, start):
            if start not in visited:
                visited.add(start)
            
            for neighbor in graph[start]:
                if neighbor not in visited:
                    dfs(graph, neighbor)
            

        for node in range(n):
            if node not in visited:
                dfs(adjList, node)
                numConnComponents += 1

        print(numConnComponents)

        return numConnComponents

        