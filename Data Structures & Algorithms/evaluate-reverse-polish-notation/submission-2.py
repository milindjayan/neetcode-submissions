class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = ("+", "-", "*", "/")
        for elem in tokens:
            if elem in operands:
                second_elem = stack.pop()
                first_elem = stack.pop()
                processed_elem = self.processElement(first_elem, second_elem, elem)
                stack.append(processed_elem)
                continue
            stack.append(int(elem))
        print(stack)
        return stack[0]
    
    def processElement(self, first_elem, second_elem, operand):
        if operand == "+":
            return first_elem + second_elem
        elif operand == "*":
            return first_elem * second_elem
        elif operand == "-":
            return first_elem - second_elem
        else:
            return int(first_elem / second_elem)
