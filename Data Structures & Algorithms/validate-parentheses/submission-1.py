class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        # stack.append('{')
        # print(stack)
        # print(stack.pop())
        # print(stack.pop())
        closeDict = {}
        closeDict['('] = ')'
        closeDict['{'] = '}'
        closeDict['['] = ']'
        for c in s:
            if c in ['(', '{', '[']:
                stack.append(c)
            else:
                if stack == []:
                    return False
                expected = closeDict[stack.pop()]
                if expected != c:
                    return False

        return stack == []