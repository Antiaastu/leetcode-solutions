class Solution:
    def gardenNoAdj(self, n: int, paths: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        for a,b in paths:
            adj[a].append(b)
            adj[b].append(a)
        ans = [0] * (n+1)
        def bfs(start):
            queue = deque([(start, 1)])
            ans[start] = 1
            while queue:
                vertex, flower = queue.popleft()
                for neigh in adj[vertex]:
                    if ans[neigh] == 0:
                        next_flower = flower + 1 #always use the flower of the parent
                        if next_flower > 4:
                            next_flower = 1
                        ans[neigh] = next_flower
                        queue.append((neigh, next_flower))
                    if ans[neigh] == ans[vertex]:#then if there is any matching, just change the type of flower
                        if ans[vertex] > 3:
                            ans[neigh] = 1
                        else:
                            ans[neigh] = ans[vertex] + 1
        for i in range(1,n+1):
            if ans[i] == 0:
                bfs(i)
        return ans[1:]
