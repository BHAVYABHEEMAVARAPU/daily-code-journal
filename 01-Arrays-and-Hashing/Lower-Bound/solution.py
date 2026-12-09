class Solution:
    def lowerBound(self, nums, x):
        ans = len(nums)
        l, h = 0, len(nums) - 1

        while l <= h:
            mid = (l + h) // 2

            if nums[mid] >= x:
                ans = mid
                h = mid - 1
            else:
                l = mid + 1

        return ans
