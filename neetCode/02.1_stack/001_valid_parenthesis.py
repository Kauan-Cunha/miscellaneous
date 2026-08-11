class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for l in s:
            if l in {'(', '[', '{'}:
                stack.append(l)
            elif l in {')', ']', '}'} and len(stack) == 0:
                return False
            elif l == ')':
                if stack[-1] != '(':
                    return False
                stack.pop()
            elif l == ']':
                if stack[-1] != '[':
                    return False
                stack.pop()
            elif l == '}':
                if stack[-1] != '{':
                    return False
                stack.pop()

        if len(stack) != 0:
            return False

        return True

sol = Solution()
print(sol.isValid('{[]}'))