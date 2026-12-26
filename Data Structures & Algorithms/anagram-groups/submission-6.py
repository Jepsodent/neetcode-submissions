class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sortedDict = {}
        res =[]
        for i in strs: 
            sortedString = "".join(sorted(i))
            group = sortedDict.get(sortedString, [])
            group.append(i)
            sortedDict[sortedString] = group
        
        for key, item in sortedDict.items(): 
            res.append(item)
        return res