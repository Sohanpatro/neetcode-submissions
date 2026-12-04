import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        cleanedS = re.sub(r'[^\w]', '', s)
        reversedS = cleanedS[::-1]

        return reversedS == cleanedS