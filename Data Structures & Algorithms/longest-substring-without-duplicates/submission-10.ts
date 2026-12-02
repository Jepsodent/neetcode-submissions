class Solution {
    /**
     * @param {string} s
     * @return {number}
     */
    lengthOfLongestSubstring(s: string): number {
        let maxString:Set<string>=  new Set()
        let max = 0
        let l = 0
        let r = 0
        let counter= 0
        for(let i = 0 ; i < s.length ; i++){
            while(maxString.has(s[i])){
                maxString.delete(s[l])
                l++
                counter--
            }
            maxString.add(s[i])
            r++
            counter++
            if(max < counter){
                max = counter
            }
        }
        return max
    }

}
