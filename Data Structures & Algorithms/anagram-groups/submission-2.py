class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mappings = {}
        for anagram in strs:
            key = ""
            for c in sorted(anagram):
                key += c
            if key not in mappings:
                mappings[key] = []
            mappings[key].append(anagram)
        return list(mappings.values())
            