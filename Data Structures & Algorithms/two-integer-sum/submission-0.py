class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numbers = {}

        for i in range(len(nums)):
            num = nums[i]
            leftover = target - num
            if leftover in numbers:
                return [numbers[leftover], i]
            numbers[num] = i