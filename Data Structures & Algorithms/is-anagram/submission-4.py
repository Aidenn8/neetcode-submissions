class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        
        dic = {}
        for i in range(len(s)):
            if(s[i] not in dic.keys()):
                dic[s[i]] = 1
            else:
                dic[s[i]] += 1
        dic2 = {}
        for i in range(len(t)):
            if(t[i] not in dic2.keys()):
                dic2[t[i]] = 1
            else:
                dic2[t[i]] += 1
        return dic == dic2
        