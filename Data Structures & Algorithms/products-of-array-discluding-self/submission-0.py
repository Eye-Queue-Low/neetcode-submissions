class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # if there is a 0 in the list, then everything except that index will be zero
        # if there are two or more 0's, then everything is 0
        zero_spot = None

        product = 1
        for i, num in enumerate(nums):
            if num == 0 and zero_spot == None:
                 zero_spot = i
            elif num == 0 and zero_spot != None:
                return [0] * len(nums)
            else:
                product *= num
            
        final = []
        for i, num in enumerate(nums):
            if zero_spot != None:
                if len(final) == zero_spot:
                    final.append(product)
                else:
                    final.append(0)
            else:
                final.append(int(product/num))

        return final
            
        

