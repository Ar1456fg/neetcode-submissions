class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token == '+':
                value = stack[-1] + stack[-2]
                stack.pop()
                stack.pop()
                stack.append(value)
            elif token == '*':
                value = stack[-1] * stack[-2]
                stack.pop()
                stack.pop()
                stack.append(value)
            elif token == '-':
                value = stack[-2] - stack[-1]
                stack.pop()
                stack.pop()
                stack.append(value)
            elif token == '/':
                value = int(stack[-2] / stack[-1])
                stack.pop()
                stack.pop()
                stack.append(value)
            else:
                stack.append(int(token))
        return stack[-1]