class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def operations(num1, num2 , symbol): 
            if symbol == "+": 
                return num1 + num2
            elif symbol == "-": 
                return num1 - num2
            elif symbol == "*": 
                return num1 * num2
            elif symbol == "/": 
                return int(num1 / num2)
        
        symbol = {"+", "-", "/", "*"}
        numberSeen  = []
        for i in tokens: 
            if i not in symbol: 
                numberSeen.append(int(i))
            else: 
                topNumber = numberSeen.pop()
                secondNumber = numberSeen.pop()
                number = operations(secondNumber, topNumber, i)
                numberSeen.append(number)
        print(numberSeen)

        return numberSeen[0]
            