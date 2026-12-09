
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        con = 0
        c = 0

        for num in nums:
            if num == 1:
                c += 1
                con = max(con, c)
            else:
                c = 0

        return con
