class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: 
            return 0
        seen = set()
        for i in nums: 
            seen.add(i)
        maxCount = 1
        for num in seen:
            if (num - 1) not in seen: 
                currCount = 1
                while (currCount + num) in seen: 
                    currCount += 1
                maxCount = max(maxCount , currCount)

        return maxCount
