class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ret = []

        for i, s in enumerate(strs):
            c = Counter(s)
            if len(ret) == 0:
                ret.append([s])
            else:
                for j, r in enumerate(ret):
                    if c == Counter(r[0]):
                        r.append(s)
                        break
                    elif j == len(ret) - 1:
                        ret.append([s])
                        break

        return ret