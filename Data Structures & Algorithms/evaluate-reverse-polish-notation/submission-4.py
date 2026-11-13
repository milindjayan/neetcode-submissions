class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        operators = {"+", "-", "*", "/"}

        def performMath(a, b, token):
            if token == "+":
                return a + b
            elif token == "*":
                return a * b
            elif token == "/":
                return int(a/b)
            else:
                return a - b

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                second_elem = stack.pop()
                first_elem = stack.pop()
                stack.append(performMath(first_elem, second_elem, token))
        return stack[0]


        