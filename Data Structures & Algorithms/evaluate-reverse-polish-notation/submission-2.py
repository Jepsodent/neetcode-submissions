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
        numberSeen = []

        for i in tokens:
            if i in symbol: 
                secondNumber = numberSeen.pop()
                firstNumber = numberSeen.pop()
                result = operations(firstNumber, secondNumber, i)
                numberSeen.append(result)
            else: 
                number = int(i)
                numberSeen.append(number)
        return numberSeen[0]

            