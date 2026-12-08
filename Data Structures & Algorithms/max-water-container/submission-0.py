# import heapq

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # print(heapq.nlargest(2, [1, 2, -1, 3]))

        # l and r are the indices of the final container's left and right edges.

        l = 0
        r = len(heights)-1
        maxA = min(heights[l], heights[r]) * (r-l)

        while (l<r):
            w = r-l
            area = min(heights[l], heights[r]) * w

            if area > maxA:
                maxA = area
            
            if heights[r] > heights[l]:
                l+=1
            else:
                r-=1

        return maxA
