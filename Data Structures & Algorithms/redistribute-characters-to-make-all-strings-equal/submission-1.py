class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        from collections import Counter

        finalStr = ""
        for word in words:
            finalStr += word

        count = Counter(finalStr)

        for char in count:
            if count[char] % len(words) != 0:
                return False
        return True