class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        path = []
        res = []
        def bt(start,rem):
            if sum(path) == target:
                if rem == 0:
                    res.append(path[:])
                    return
            for i in range(start,len(candidates)):
                path.append(candidates[i])
                bt(start+1,rem-start)
                path.pop()
        bt(0,7)
        return res
