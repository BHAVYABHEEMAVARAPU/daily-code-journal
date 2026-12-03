
class Solution:
    def rotateArrayByOne(self, nums):
        n = len(nums)

        if n == 0:
            return nums

        temp = nums[0]

        for i in range(n):
            if i != n - 1:
                nums[i] = nums[i + 1]
            else:
                nums[i] = temp

        return nums
