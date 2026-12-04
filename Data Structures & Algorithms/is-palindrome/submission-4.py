import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # s = s.lower()
        # cleanedS = re.sub(r'[^\w]', '', s)
        # reversedS = cleanedS[::-1]

        # return reversedS == cleanedS

        i, j = 0, len(s)-1
        while (i<j):
            # skipping non alpha numeric characters
            if not (s[i].isalnum()):
                i+=1
                continue
            if not s[j].isalnum():
                j-=1
                continue
            
            if s[i].lower() != s[j].lower():
                return False
            i+=1
            j-=1
        return True
