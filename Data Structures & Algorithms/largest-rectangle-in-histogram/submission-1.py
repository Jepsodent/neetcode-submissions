class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []

        for i in range(len(heights)): 
            currHeight = heights[i]
            index = i
            while stack and currHeight <= stack[-1][1]: 
                start, heightStack = stack.pop()
                maxArea = max(maxArea, heightStack * (i - start))
                index = start

            stack.append([index, heights[i]])

        while len(stack) > 0:
            start,  heightStack = stack.pop() 
         
            maxArea = max(maxArea, heightStack * (len(heights) - start))
        
        return maxArea
        
