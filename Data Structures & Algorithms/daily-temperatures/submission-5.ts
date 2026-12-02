class Solution {
    /**
     * @param {number[]} temperatures
     * @return {number[]}
     */
    dailyTemperatures(temperatures: number[]): number[] {
        const output = new Array(temperatures.length).fill(0)
        const stack:number[] = []
        for(let i = 0 ; i < temperatures.length; i++){
            // console.log(temperatures[stack.at(-1)], temperatures[i])
            while(stack.length !== 0 && temperatures[stack.at(-1)] < temperatures[i]){
                const previousIndex = stack.pop()
                // console.log(i - previousIndex)
                output[previousIndex] =  i -  previousIndex
            }
            stack.push(i)
        }

        return output
    }
}
