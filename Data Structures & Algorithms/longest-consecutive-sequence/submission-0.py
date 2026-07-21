class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = set(nums)

        mins = set(nums)
        for num in n:
            if (num-1) in mins:
                mins.remove(num)

        longest = 0
        for m in mins:
            curr = m
            seq = 1
            while curr+1 in n:
                seq += 1
                curr = curr+1
            if seq > longest:
                longest = seq

        return longest