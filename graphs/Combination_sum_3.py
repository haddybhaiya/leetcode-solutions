class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        path = []
        res = []
        def bt(s,r):
            if len(path ) == k:
                if r == 0:
                    res.append(path[:])
                    return 
            for j in range(s,10):
                if j > r:
                    break
                path.append(j)
                bt(j+1,r-j)
                path.pop()
        bt(1,n)
        return res
