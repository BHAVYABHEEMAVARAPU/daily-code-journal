
class Solution:
    def largestElement(self, nums):
        n = len(nums)
        max_num = nums[0]
        i = 0

        while i < n:
            if nums[i] >= max_num:
                max_num = nums[i]
            i += 1

        return max_num
