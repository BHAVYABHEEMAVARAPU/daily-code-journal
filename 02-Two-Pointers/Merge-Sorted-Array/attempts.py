
# Attempt 1: Nested loops
class Solution:
    def merge(self, nums1, m, nums2, n):
        for i in range(m + n):
            for j in range(n):
                if nums1[i] == 0:
                    nums1[i] = nums2[j]
                    nums2[j] = 0

        return nums1.sort()


# Attempt 2: Slice assignment and sorting
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        nums1[m:] = nums2
        return nums1.sort()
