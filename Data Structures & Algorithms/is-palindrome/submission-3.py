class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isAlphaNum(c): # c is a char
            cnum = ord(c)
            if (ord('0') <= cnum and cnum <= ord('9')):
                return True
            if (ord('A') <= cnum and cnum <= ord('Z')):
                return True
            if (ord('a') <= cnum and cnum <= ord('z')):
                return True
            return False

        # construct simple str
        new_s = ""
        for c in s:
            if isAlphaNum(c):
                new_s += c.lower()
            
        # construct reverse new_c
        reverse_s = ""
        for i in range(len(new_s)-1, -1, -1):
            c = new_s[i]
            reverse_s += c

        return new_s == reverse_s
        