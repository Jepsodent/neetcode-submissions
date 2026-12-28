class MinStack:

    def __init__(self):
        self.minstack= []
        self.stack = []
    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minstack) > 0 and self.minstack[-1] > val: 
            self.minstack.pop()
            self.minstack.append(val)
        elif len(self.minstack) == 0: 
            self.minstack.append(val)
            
    def pop(self) -> None:
        if self.stack[-1] == self.minstack[-1]: 
            self.stack.pop()
            self.minstack.pop()
            for i in self.stack: 
                if len(self.minstack) > 0 and self.minstack[-1] > i: 
                    self.minstack.pop()
                    self.minstack.append(i)
                elif len(self.minstack) == 0: 
                    self.minstack.append(i)
        else: 
            self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
