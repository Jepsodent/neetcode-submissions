class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()
        res = []

        def backtracking(currArray, index, sisa):
            print(currArray, index, sisa)
            if sisa == 0: 
                res.append(list.copy(currArray))
                return
            elif sisa < 0: 
                print("masuk")
                return 

            for i in range(index, len(candidates)): 
                if i > index and candidates[i] == candidates[i - 1]: 
                    continue
                if sisa - candidates[i] < 0: 
                    break
                currArray.append(candidates[i])
                backtracking(currArray, i + 1, sisa - candidates[i])
                currArray.pop()
            return
        backtracking([], 0 , target)

        return res