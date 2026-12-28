class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = len(temperatures) * [0]
        seen = []
        #seen -> [(temperatures, index), (temperatures,index)]
        for index, temp in enumerate(temperatures):
            while len(seen) > 0 and seen[-1][0] < temp:
                tmpVal = seen.pop()
                res[tmpVal[1]] = index - tmpVal[1]            
            #appending the value
            seen.append((temp, index))
        
        return res