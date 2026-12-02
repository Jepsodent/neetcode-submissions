class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {string}
     */
    minWindow(s: string, t: string): string {
        let left = 0
        let match = 0
        let start = 0
        let bestLength = Infinity
        const window: Map<string, number> = new Map()
        const need:Map<string, number> = new Map()
        for(let i = 0 ; i < t.length; i++){
            need.set(t[i], (need.get(t[i]) ?? 0) + 1)
        }
        for(let right = 0 ; right < s.length; right++){
            const rightChar = s[right]
            if(need.has(rightChar)){
                const count = (window.get(rightChar) ?? 0 ) + 1
                window.set(rightChar, count)
                if(count <= need.get(rightChar)){
                    match++
                }
            }
            while(match === t.length){
                const currentLength = right - left + 1;
                if(currentLength < bestLength){
                    bestLength = currentLength
                    start = left
                }
                const leftChar = s[left]
                if(need.has(leftChar)){
                    const count = window.get(leftChar) - 1
                    window.set(leftChar, count)
                    if(count < need.get(leftChar)){
                        match--
                    }
                }
                left++ 
            }
        }
        return bestLength === Infinity ? "" : s.substring(start, start+bestLength)

    }
}
