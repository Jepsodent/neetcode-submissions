class Solution {
    /**
     * @param {string} s
     * @param {number} k
     * @return {number}
     */
    characterReplacement(s: string, k: number): number {
        let left = 0
        let max = 0 
        const window:Map<string, number> = new Map()
        for(let right = 0; right < s.length ; right++){
            const count = [...window.values()].reduce((sum, curr) => sum + curr, 0)
            window.set(s[right], (window.get(s[right]) ?? 0 ) + 1)
            if(count - Math.max(...window.values()) >= k ){
                const getChar = s[left]
                const count = window.get(s[left])
                if(count === 1){
                    window.delete(getChar)
                }else{
                    window.set(getChar, count - 1)
                }
                left++
            }else{ 
                if(max < count){
                    max = count
                }
            }
        }
        console.log(window)
        return max + 1


    }
}
