class Solution {
    /**
     * @param {number[]} nums
     * @return {number[]}
     */
    productExceptSelf(nums: number[]): number[] {
        const res: number[] = []
        const prefix: number[] = []
        const suffix: number[] = []
        let prefixAwal = 1
        let suffixAwal = 1
        for(let i = 0 ; i < nums.length; i++){
            prefix.push(prefixAwal)
            prefixAwal = prefixAwal * nums[i]
        }
        for (let i = nums.length -1 ; i >=0; i--){
            suffix[i] = suffixAwal
            suffixAwal = suffixAwal * nums[i]
        }
        for(let i = 0 ; i < nums.length ;i++){
            const hasil = suffix[i] * prefix[i]
            res.push(hasil)
        }
        
        return res
    }
}
