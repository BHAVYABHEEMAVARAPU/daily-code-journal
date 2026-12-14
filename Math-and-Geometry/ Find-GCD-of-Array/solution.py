class Solution:
    def findGCD(self, nums: list[int]) -> int:
        first = min(nums)
        last = max(nums)

        for i in range(first, 0, -1):
            if first % i == 0 and last % i == 0:
                return i

        return 1
