class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        mappedParantheses = {
            ")": "(", 
            "]": "[",
            "}": "{"
        }
        stack = []
        for i in s: 
            if i in mappedParantheses.keys():             
                if stack and mappedParantheses[i] == stack[-1]: 
                    stack.pop()
                    continue
                else: 
                    return False
            stack.append(i)

        return True if len(stack) == 0 else False

