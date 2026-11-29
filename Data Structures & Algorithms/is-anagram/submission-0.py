class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = {}
        t1 = {}
        for key in s:
            s1[key] = s1.get(key, 0) + 1
        for key in t:
            t1[key] = t1.get(key, 0) + 1
        return (s1 == t1)
        
            

       
        