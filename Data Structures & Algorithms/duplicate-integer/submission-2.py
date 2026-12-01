class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums.sort()
        # for i in range(0, len(nums)-1):
        #     if nums[i] == nums[i+1]:
        #         return True
        # return False
        hset = set()
        for num in nums:
            if num in hset:
                return True
            else:
                hset.add(num)
        return False
        