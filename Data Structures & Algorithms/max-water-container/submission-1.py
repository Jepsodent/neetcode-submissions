class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxNow = 0
        while left < right: 
            height = min(heights[left], heights[right])
            maxWater = height * (right - left)
            maxNow = max(maxNow, maxWater)
            
            if heights[left] < heights[right]: 
                left += 1
            else: 
                right -=1
            
        return maxNow