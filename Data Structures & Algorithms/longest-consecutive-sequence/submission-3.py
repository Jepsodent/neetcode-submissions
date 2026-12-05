class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
    
        numsSet = set(nums)
        maxLen = 0
        startNum = 0
        for num in numsSet: 
            if num - 1 not in numsSet: 
                startNum = num
                maxCurr = 0
                while startNum + 1 in numsSet: 
                    maxCurr += 1
                    startNum = startNum + 1
                maxLen = max(maxLen, maxCurr + 1)
        
        return maxLen
        

        