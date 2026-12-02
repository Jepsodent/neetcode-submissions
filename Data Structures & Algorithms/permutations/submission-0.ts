class Solution {
    /**
     * @param {number[]} nums
     * @return {number[][]}
     */
    permute(nums: number[]): number[][] {
        const result:number[][]= []
        const path: number[] = []
        const used = []
        function backTrack(){
            if(path.length === nums.length){
                result.push([...path])
                return
            }

            for(let i = 0 ; i < nums.length; i++){
                if(used[i] === true ){
                    continue
                }
                path.push(nums[i])
                used[i] = true
                backTrack()
                used[i] =false
                path.pop()
            }
        }
        backTrack()
        return result

    }
}
