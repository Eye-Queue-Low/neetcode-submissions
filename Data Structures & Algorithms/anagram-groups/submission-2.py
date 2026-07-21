class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}

        for s in strs:
            count = [0] * 26
            for char in s:
                count[ord(char) - ord('a')] += 1
            
            tcount = tuple(count)
            if tcount in ans:
                ans[tcount].append(s)
            else:
                ans[tcount] = [s]

        return list(ans.values())