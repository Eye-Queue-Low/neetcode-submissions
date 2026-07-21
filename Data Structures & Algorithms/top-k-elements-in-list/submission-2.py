class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        catalog = {}
        for num in nums:
            if num in catalog:
                catalog[num] += 1
            else:
                catalog[num] = 1
        
        bucket = [[] for i in range(len(nums) + 1)]
        for n, c in catalog.items():
            bucket[c-1].append(n)
        
        out = []
        for i in range(len(bucket)-1, -1, -1):
            for num in bucket[i]:
                out.append(num)
                if len(out) >= k:
                    return out