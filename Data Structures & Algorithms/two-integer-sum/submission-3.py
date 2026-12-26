class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)): 
            sub = target - nums[i]
            # print(sub, seen)
            if sub in seen: 
                return [seen[sub] , i]
            seen[nums[i]] = i
        return []
