class Solution:
    def minDeletion(self, s: str, k: int) -> int:

      from collections import Counter
      import heapq
      cnt =Counter(s)
      n=list(cnt.values())
      heapq.heapify(n)
      res =0
      m=len(n)-k
      while m>0:
          res+=heapq.heappop(n)
          m-=1
      return res
