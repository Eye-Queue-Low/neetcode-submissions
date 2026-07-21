class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        catalog = {}

        for i, s in enumerate(strs):
            counts = [0] * 26
            for c in s:
                counts[ord(c) - ord('a')] += 1
            count = tuple(counts)

            if count in catalog:
                catalog[count].append(s)
            else:
                catalog[count] = [s]

        return list(catalog.values())