
class Solution(object):
    def rob(self, nums):
        def helper(arr):
            n = len(arr)

            if n == 0:
                return 0
            if n == 1:
                return arr[0]

            dp = [0] * (n + 1)

            dp[1] = arr[0]

            for i in range(2, n + 1):
                take = arr[i - 1] + dp[i - 2]
                skip = dp[i - 1]

                dp[i] = max(take, skip)

            return dp[n]

        if len(nums) == 1:
            return nums[0]

        return max(
            helper(nums[:-1]),
            helper(nums[1:])
        )
      
