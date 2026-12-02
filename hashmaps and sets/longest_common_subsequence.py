class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not nums:
            return 0
        maxi = 0
        seen = set(nums)
        for i in seen:
            if i-1 not in seen:#indicates that ith is starting of sequence
                cnt = 1
                m = i
                while m+1 in seen:
                    cnt+=1
                    m+=1
                maxi = max(maxi,cnt)
            
        return maxi
