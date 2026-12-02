class Solution {
    /**
     * @param {number[]} numbers
     * @param {number} target
     * @return {number[]}
     */
    twoSum(numbers: number[], target: number): number[] {
        const map:Map<number, number> = new Map()
        // hasil: index
        const result = []
        for(let i = 0 ; i< numbers.length; i++){
            const hasil = target - numbers[i]
            if(map.has(numbers[i])){
                result.push(map.get(numbers[i])+1)
                result.push(i+1)
                break
            }else{ 
                map.set(hasil, i)
            }
        }

        return result


    }
}
