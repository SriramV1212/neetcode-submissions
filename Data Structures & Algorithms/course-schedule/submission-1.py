class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = {i:[] for i in range(numCourses)}

        for course,prereq in prerequisites:
            graph[course].append(prereq)

        visited = set()
        path = set()


        
        def dfs(node,path):
            if node in path:
                return False

            if node in visited:
                return True

            
            path.add(node)

            for neighbor in graph[node]:
                if not dfs(neighbor,path):
                    return False

            path.remove(node)
            visited.add(node)

            return True
        

        for node in graph:
            if node not in visited:
                if not dfs(node,path):
                    return False


        return True
        