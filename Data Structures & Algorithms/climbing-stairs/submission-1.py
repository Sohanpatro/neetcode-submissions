class Solution:
    ansHM = {}
    ansHM[1] = 1
    ansHM[2] = 2

    def climbStairs(self, n: int) -> int:
        if n in self.ansHM:
            return self.ansHM[n]

        if n > 2:
            self.ansHM[n] = self.climbStairs(n-1) + self.climbStairs(n-2)

        return self.ansHM[n]