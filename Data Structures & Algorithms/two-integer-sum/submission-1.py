class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        catalog = {}

        for i, num in enumerate(nums):
            left = target - num

            if left in catalog:
                return [catalog[left], i]
            else:
                catalog[num] = i