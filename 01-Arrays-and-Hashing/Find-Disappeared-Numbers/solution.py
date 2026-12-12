
from typing import List

class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        l = []
        i = 1

        while i <= len(nums):
            if i not in nums:
                l.append(i)
            i += 1

        return l
