class Solution {
    /**
     * @param {string} s
     * @return {number}
     */
    lengthOfLongestSubstring(s: string): number {
        let maxString:Set<string> = new Set()
        let max = 0 
        let left = 0
        let right= 0
        let counter = 0
        for(let i = 0 ; i < s.length; i++){
            if(!maxString.has(s[i])){
                maxString.add(s[i])
                counter++
            }else{ 
                while(maxString.has(s[i])){
                    maxString.delete(s[left])
                    left++
                    counter--
                }
                maxString.add(s[i])
                counter++
            }
            if(max < counter){
                max = counter
            }
            right++
        }
        return max
    }

}
