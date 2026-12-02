class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @returns {number[][]}
     */
    combinationSum(nums: number[], target: number): number[][] {
        const output = []
        const current = []
        function backTracking(index: number, remaining: number){
            if(remaining === 0){
                output.push([...current])
                return 
            }
            if(remaining < 0){
                return 
            }

            for(let i = index ; i < nums.length ; i++ ){
                let value = nums[i]
                current.push(value)
                backTracking(i, remaining - value)
                current.pop()
            }
            
        }
        backTracking(0, target)
        return output
    }

}
