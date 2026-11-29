from functools import lru_cache
class Solution:
    def tribonacci(self, n: int) -> int:
        @lru_cache(None)
        def solve(n):
            if n == 0:
                return 0
            if n == 1 or n==2:
                return 1
            return solve(n-1)+solve(n-2)+solve(n-3)
        return solve(n)

  class Solution:
    def tribonacci(self, n: int) -> int:
        dp = [0,1,1]
        for i in range(3,n+1):
            val = dp[i-1]+dp[i-2]+dp[i-3]
            dp.append(val)
        return dp[n]
