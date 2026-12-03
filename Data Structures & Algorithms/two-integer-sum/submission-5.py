class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_index = {}
        for i, n in enumerate(nums):
            comp = target - n
            if comp in seen_index and seen_index[comp] !=i:
                return [seen_index[comp], i]
            seen_index[n] = i


        
        return []