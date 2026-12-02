class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs: string[]): string[][] {
        const map: Map<string, number[]> = new Map()
        const output: string[][] = []
        for (let i =0 ; i < strs.length; i++){
            const sortedWord = strs[i].split('').sort().join('')
            map.set(sortedWord, [...(map.get(sortedWord) ?? []), i])
        }
        for (const key of map){ 
            let temp = []
            for(const index of key[1]){
                temp.push(strs[index])
            }
            output.push([...temp])
            temp = []
        }

        return output


    }
}
