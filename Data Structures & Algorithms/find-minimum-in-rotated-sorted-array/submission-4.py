class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        left = 0
        right = len(nums) - 1

        while left < right: 
            middle = left + (right - left) // 2
            print(nums[left], nums[middle], nums[right])
            if nums[middle] > nums[right]: 
                left = middle + 1
            elif nums[middle] < nums[right]: 
                right = middle 
        return nums[left]

        