class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        # stack.append('{')
        # print(stack)
        # print(stack.pop())
        # print(stack.pop())
        openToClose = {}
        openToClose['('] = ')'
        openToClose['{'] = '}'
        openToClose['['] = ']'
        for c in s:
            if c in openToClose:
                stack.append(c)
            else:
                if stack == []:
                    return False
                expected = openToClose[stack.pop()]
                if expected != c:
                    return False

        return stack == [] # this I forgot