class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        from collections import Counter
        cnt = Counter(arr)
        m=1
        val = {}
        for i,freq in cnt.items():
            if freq ==1:
                val[i]=m
                m+=1
        for i,f in val.items():
            if f==k:
                return i
        return ""
