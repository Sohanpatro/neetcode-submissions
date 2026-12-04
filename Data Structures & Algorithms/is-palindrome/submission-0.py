import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        print(s)
        cleanedS = re.sub(r'[^\w]', '', s)
        print("cleanedS - ", cleanedS)
        reversedS = cleanedS[::-1]
        print("reversedS- ", reversedS)

        return reversedS == cleanedS