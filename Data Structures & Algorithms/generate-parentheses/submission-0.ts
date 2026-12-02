class Solution {
    /**
     * @param {number} n
     * @return {string[]}
     */
    generateParenthesis(n: number): string[] {
        const answer = []
        const curr = []
        function recursive(brackOpen:number , brackClose:number ) { 
            if(brackOpen === n && brackClose === n){
                answer.push(curr.join(''))
                return; 
            }
            if(brackOpen < n){
                curr.push('(')
                recursive(brackOpen+1 , brackClose)
                curr.pop()
            }

            if(brackClose < brackOpen){
                curr.push(')')
                recursive(brackOpen, brackClose+1)
                curr.pop()
            }
            return
        }
        recursive(0,0)
        return answer
    
    }

}
