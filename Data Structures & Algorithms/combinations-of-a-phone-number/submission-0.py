class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        mapDigit ={
            "2": "abc", 
            "3": "def", 
            "4": "ghi", 
            "5": "jkl", 
            "6": "mno", 
            "7": "pqrs", 
            "8": "tuv", 
            "9": "wxyz", 
        }


        res = []
        def backTracking(currString, index): 
            if len(currString)  == len(digits):
                res.append(currString)
                return
            
            for value in mapDigit[digits[index]]: 
                backTracking(currString + value, index+ 1)

        backTracking("",0)

        return res

        