class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        for x in strs:
            key = tuple(sorted(x))
            if key not in m:
                m[key] = []
            m[key].append(x)

        return list(m.values())


