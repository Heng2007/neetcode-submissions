class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_a = 0
        n = len(heights)
        left = 0
        right = n-1
        while left<right:
            if heights[left]<heights[right]:
                if heights[left]*abs(right-left)>max_a:
                    max_a = heights[left]*abs(right-left)
                left+=1
            elif heights[right]<heights[left]:
                if heights[right]*abs(right-left)>max_a:
                    max_a = heights[right]*abs(right-left)
                right-=1
            else:
                if heights[left]*abs(right-left)>max_a:
                    max_a = heights[left]*abs(right-left)
                left+=1
                right-=1
        return max_a

