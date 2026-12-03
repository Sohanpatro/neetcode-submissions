class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr = []
        for i, n in enumerate(nums):
            arr.append([n, i])

        arr.sort()
        i=0
        j=len(nums)-1

        while i<j:
            tot = arr[i][0] + arr[j][0]
            if tot == target:
                return [min(arr[i][1], arr[j][1]),
                    max(arr[i][1], arr[j][1])]
            elif tot > target:
                j-=1
            else:
                i+=1
        return []