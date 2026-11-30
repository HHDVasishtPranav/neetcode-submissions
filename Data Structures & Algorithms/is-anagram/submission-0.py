class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        f_s={}
        f_t = {}
        for i in s:
            if i not in f_s:
                f_s[i] = 1
            else:
                f_s[i]+=1
        for i in t:
            if i not in f_t:
                f_t[i] = 1
            else:
                f_t[i] +=1
        return f_s == f_t