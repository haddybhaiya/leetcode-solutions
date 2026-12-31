class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        adj = defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()
        maxi = -1
        ans = -1
        for i,j in adj.items():
            val = len(j)
            if val>maxi:
                maxi = val
                ans = i
            
        return ans

        # def dfs(node):
        #     visited.add(node)
        #     for nxt in adj[node]:
        #         if nxt in visited:
        #             ans.append(nxt)
        #         else:
        #             dfs(nxt)

        # dfs(edges[0][0])
        # return ans[0]
