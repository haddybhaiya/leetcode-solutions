class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        n = len(obstacleGrid[0])
        m = len(obstacleGrid)
        dp = [[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if obstacleGrid[i][j] == 1:
                    dp[i][j] = 0
                elif i ==0 and j ==0:
                    dp[i][j] = 1
                else:
                    top = dp[i-1][j] if i >0 else 0
                    left = dp[i][j-1] if j >0 else 0
                    dp[i][j] = top + left
        return dp[m-1][n-1]
