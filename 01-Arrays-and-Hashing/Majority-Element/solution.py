class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = {}
        m = len(nums) // 2

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num in freq:
            if freq[num] > m:
                return num

        return -1
