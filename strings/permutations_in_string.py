from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        dic_1 = Counter(s1)
        win = len(s1)
        for i in range(len(s2) - win+1):
            val = Counter(s2[i:i+win])
            if dic_1 == val:
                return True
        return False
