class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = {}
        visiting = set()
        ordered = []
        for i in range(numCourses):
            adjList[i] = []
        for src,dest in prerequisites:
            lst = adjList[src]
            lst.append(dest)
            adjList[src] = lst
        #print(adjList)
        def dfs(graph, start):
            if start in visiting: 
                return False
            neighbors = graph[start]
            if not neighbors:
                ordered.append(start)
                return True
            visiting.add(start)
            for neighbor in neighbors:
                if neighbor in ordered:
                    continue
                if not dfs(graph, neighbor):
                    return False
            visiting.remove(start)
            ordered.append(start)
            return True
        for course in range(numCourses):
            if course not in ordered:
                res = dfs(adjList, course)
                if not res:
                    return []
        return ordered