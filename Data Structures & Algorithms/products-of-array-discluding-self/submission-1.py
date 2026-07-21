class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = {}

        out = []

        product = 1
        for i in range(len(nums)):
            num = nums[i]
            products[i] = product
            product *= num

        product = 1
        for i in range(len(nums)-1, -1, -1):
            num = nums[i]
            products[i] *= product
            product *= num

        return list(products.values())
        

