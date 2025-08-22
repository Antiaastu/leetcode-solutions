class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        n = len(graph)
        ans = []
        def dfs(vertex,path):
            path.append(vertex)
            if vertex == n-1:
                ans.append(path[:])
            else:
                for neigh in graph[vertex]:
                    dfs(neigh, path)
            path.pop()
        dfs(0,[])
        # def backtrack(vertex,path):
        #     if vertex == n-1:
        #         ans.append(path[:])
        #         return
        #     for neigh in graph[vertex]:
        #         path.append(neigh)
        #         backtrack(neigh, path)
        #         path.pop()
        # backtrack(0,[0])
        # print(ans)
        return ans
