class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s_d = {}
        t_d = {}

        for char in s:
            if char in s_d:
                s_d[char] += 1 
            else:
                s_d[char] = 1

        for char in t:
            if char not in s_d:
                return False
            if char in t_d:
                t_d[char] += 1
                if t_d[char] > s_d[char]:
                    return False
            else:
                t_d[char] = 1

        if len(s_d) != len(t_d):
            return False
        
        for i in t_d:
            if s_d[i] != t_d[i]:
                return False

        return True


