class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s: string): boolean {
        if(s.length <= 1){
            return false 
        }

       const objAnswer = { 
        "}": "{",
        ")": "(",
        "]": "[",
       }
        const stack = []
        for(let i = 0 ; i < s.length ; i++){
            if(!objAnswer[s[i]]){
                stack.push(s[i])
            }else{ 
                const top = stack.at(-1)
                if(objAnswer[s[i]] === top){
                    stack.pop()
                }else{
                    return false; 
                }
            }
        }
        if(stack.length > 0){
            return false
        }else{
            return true
        }
    }
}
