class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        summ = 0
        maxi = -float('inf')
        for x in nums:
            summ+=x
            maxi = max(maxi,summ)
            if summ<0:
                summ= 0
        return maxi
