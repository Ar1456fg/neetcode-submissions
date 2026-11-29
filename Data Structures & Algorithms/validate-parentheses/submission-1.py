class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_m = {'(' : 1, '[' : 2, '{' : 3}
        close_m = {')' : 1, ']' : 2, '}' : 3}
        for bracket in s:
            if bracket in open_m:
                stack.append(open_m[bracket])
            else:
                if stack:
                    value = stack[-1]
                    if value != close_m[bracket]:
                        return False
                    stack.pop()
                else:
                    return False
        return not stack

