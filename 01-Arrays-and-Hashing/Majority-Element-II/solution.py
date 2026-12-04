
class Solution:
    def majorityElementTwo(self, nums):
        l = set()
        f = len(nums) // 3
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for num in nums:
            if freq[num] > f:
                l.add(num)

        return list(l)
