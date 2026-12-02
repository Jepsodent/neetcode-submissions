class Solution {
    /**
     * @param {number[]} nums
     * @return {number[][]}
     */
    threeSum(nums: number[]): number[][] {
        const sortedNums = nums.sort((a,b) => a-b)
        const res = []
        for(let i = 0 ; i < sortedNums.length ; i++){
            if(i > 0 && sortedNums[i] == nums[i-1]){
                continue
            }
            let left = i + 1
            let right = sortedNums.length - 1
            while (left < right){
                const threeSum =  sortedNums[i] + sortedNums[left] + sortedNums[right]
                if(threeSum > 0){
                    right--
                }
                else if (threeSum < 0){ 
                    left++ 
                }
                else{
                    res.push([sortedNums[i] , sortedNums[left], sortedNums[right]])
                    left++ 
                    while(sortedNums[left] === sortedNums[left - 1] && left < right){ 
                        left++ 
                    }
                }
            }
        }

        return res
         



    }
}
