
class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        num_set = set(nums)

        for num in nums:
            rev = 0
            temp = num

            while temp > 0:
                r = temp % 10
                rev = rev * 10 + r
                temp = temp // 10

            if rev not in num_set:
                return num

        return -1
