class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1: 
            return nums[0]
        maxSum = 0
        currSum = nums[0]
        for i in range(len(nums)): 
            if i == 0: 
              maxSum += nums[i]  
              print(maxSum)
              continue
            if maxSum < 0 and maxSum < nums[i]: 
                maxSum = nums[i]
                currSum = max(currSum, maxSum)
                print(maxSum, currSum)
                continue
            maxSum += nums[i]
            currSum = max(currSum, maxSum)

        print("t", currSum)
        return currSum

        
        



        
        