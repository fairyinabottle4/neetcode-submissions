class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {}
        visited = set()
        visiting = set()
        for i in range(numCourses):
            adjList[i] = []
        for src, dest in prerequisites:
            lst = adjList[src]
            lst.append(dest)
            adjList[src] = lst

        def dfs(graph, start):
            nonlocal visited, visiting
            # base case: if start is already in visited, return False. This indicates presence of a cycle
            if start in visiting: #cycle detected
                return False
            # base case: if neighbors is empty, return True. This means no prerequisites, can be taken. We also increment coursesTaken.
            neighbors = graph[start]
            if not neighbors:
                visited.add(start)
                return True
            
            visiting.add(start)
        
            for neighbor in neighbors: # rely on base cases to catch invalid conditions      
                if neighbor in visited:
                    continue
                if not dfs(graph, neighbor):
                    return False
            visiting.remove(start) # I'm done with this, no need to visit again         
            visited.add(start)
            return True

        for course in range(numCourses):
            if course not in visited:
                res = dfs(adjList, course)
                if not res:
                    return False
        return True



