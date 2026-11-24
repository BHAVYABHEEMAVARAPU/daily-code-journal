class Solution:
    def searchRange(self, nums, target):
        n = len(nums)
        l, r = 0, n - 1

        while l <= r:
            if nums[l] == target and nums[r] == target:
                return [l, r]

            if nums[l] < target:
                l += 1
            else:
                r -= 1

        return [-1, -1]
