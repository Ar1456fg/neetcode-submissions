class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        for anagram in strs:
            key = tuple(sorted(anagram))
            if key not in m:
                m[key] = []
            m[key].append(anagram)
        return list(m.values())