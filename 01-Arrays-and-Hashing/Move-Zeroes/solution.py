
class Solution:
    def moveZeroes(self, nums):
        c = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                c += 1
            else:
                nums[i - c] = nums[i]

        for i in range(len(nums) - c, len(nums)):
            nums[i] = 0

        return nums
