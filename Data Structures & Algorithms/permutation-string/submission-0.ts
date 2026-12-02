class Solution {
    /**
     * @param {string} s1
     * @param {string} s2
     * @return {boolean}
     */
    checkInclusion(s1: string, s2: string): boolean {
        const mapString = new Map<string, number>();
        const checkedString = new Map<string, number>();
        const windowSize = s1.length
        for (let i = 0; i < s1.length; i++){
            const currentCount = mapString.get(s1[i]) ?? 0 
            mapString.set(s1[i], currentCount + 1);
        }
        for(let right = 0 ; right < s2.length; right++){
            const incoming = s2[right]
            checkedString.set(incoming, (checkedString.get(incoming) ?? 0) + 1)
        
            if(right >= windowSize){
                const outgoing = s2[right - windowSize]
                const count = checkedString.get(outgoing)
                if(count === 1){
                    checkedString.delete(outgoing)
                }else{
                    checkedString.set(outgoing, count - 1)
                }
            }
            console.log(checkedString)
            if(this.mapsEqual(mapString, checkedString)){
                return true
            }
        }

        return false
    }

    mapsEqual(first: Map<string, number>, second:Map<string, number>){
        if(first.size !== second.size){
            return false
        }

        for(const [key, value] of first){
            if(second.get(key) !== value){
                return false
            }
        }
        return true
    }
}

