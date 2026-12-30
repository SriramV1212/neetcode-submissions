class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        graph = {i:[] for i in range(numCourses)}

        for course,dep in prerequisites:
            graph[course].append(dep)


        def dfs(node,path):
            if node in path:
                return False

            if node in visited:
                return True

            path.add(node)

            
            for neighbor in graph[node]:
                if not dfs(neighbor,path):
                    return []


            path.remove(node)
            visited.add(node)
            result.append(node)

            return True


        visited = set()
        path = set()
        result = []


        for node in graph:
            if node not in visited:
                if not dfs(node,path):
                    return []

        
        return result
        