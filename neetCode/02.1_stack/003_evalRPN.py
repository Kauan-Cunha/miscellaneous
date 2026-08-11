from typing import List

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            aux = []
            if t.isalnum() or t[0] == '-':
                stack.append(int(t))
            elif t == '+':
                res = 0
                for _ in range(2):
                    res += stack.pop()
                stack.append(res)
            elif t == '-':
                aux.append(stack.pop())
                aux.append(stack.pop())
                res = aux.pop()
                res -= aux.pop()
                stack.append(res)
            elif t == '*':
                res = 1
                aux.append(stack.pop())
                aux.append(stack.pop())
                
                res *= aux.pop()
                res *= aux.pop()
                stack.append(res)
            elif t == '/':
                aux.append(stack.pop())
                aux.append(stack.pop())
                res = aux.pop()
                res //= aux.pop()
                    
                stack.append(res)

        return stack[0]

sol = Solution()
print(sol.evalRPN(tokens=["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))