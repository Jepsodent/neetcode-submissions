class Solution {
    /**
     * @param {number[]} nums
     * @return {number[][]}
     */
    subsets(nums: number[]): number[][] {
        const result:number[][] = []
        const path: number[] = []
        function backTrack(start){
            result.push([...path])
            
            for(let i = start; i < nums.length; i++){
                path.push(nums[i])
                backTrack(i+1)
                path.pop()
            }
            return
        }
        backTrack(0)    

        return result

    }
}
