class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1: 
            return [strs]

        mappedString = {}

        for i in strs: 
            sortedString = sorted(i)
            sortedString = "".join(sortedString)
            if sortedString not in mappedString: 
                mappedString[sortedString] = []
            mappedString[sortedString].append(i)
        
        res = []
        for key , value in mappedString.items(): 
            res.append(value)

        return res

        