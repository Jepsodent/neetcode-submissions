class MinStack {
    private stack: number[] = []
    private minStack:number[]= []
    constructor() {}


    /**
     * @param {number} val
     * @return {void}
     */
    push(val: number): void {
        this.stack.push(val)
        if(this.minStack.at(-1) >= val || this.minStack.length === 0){
            this.minStack.push(val)
        }
    }

    /**
     * @return {void}
     */
    pop(): void {
        const value = this.stack.at(-1)
        if(this.minStack.at(-1) === value){
            this.minStack.pop()
        }
        this.stack.pop()
    }

    /**
     * @return {number}
     */
    top(): number {
        return this.stack.at(-1)
    }

    /**
     * @return {number}
     */
    getMin(): number {
        return this.minStack.at(-1)
    }
}
