class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        accounted = {} # num: pos

        for pos, num in enumerate(nums):
            if num in accounted:
                return True
            else:
                accounted[num] = pos

        return False
