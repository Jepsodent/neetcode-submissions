class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
            seen = {}
            for i in nums: 
                count = seen.get(i, 0) + 1
                seen[i] = count
            res = []
            while k > 0: 
                maxCount = -1
                maxKey = -1
                # print(seen)
                for item in seen: 
                    # print(item, seen[item])
                    if seen[item] > maxCount: 
                        maxCount = seen[item]
                        maxKey = item                    
                res.append(maxKey)
                seen.pop(maxKey)
                k -= 1
            print(res)

            return res
            