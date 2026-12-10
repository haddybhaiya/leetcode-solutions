from collections import defaultdict
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        #mapping
        dic = defaultdict(list)
        for i in range(len(mappings)):
            dic[mappings[i][0]].append( mappings[i][1])

        #brute
        for i in range(len(s)-len(sub)+1):
            if s[i] == sub[0] or s[i]  in dic[sub[0]]: 
                j = 0
                while j < len(sub):
                    if s[i+j] != sub[j]:
                        if  s[i+j] not in dic[sub[j]]  :
                            break
                    j+=1
                if j == len(sub):
                    return True
            
        return False
