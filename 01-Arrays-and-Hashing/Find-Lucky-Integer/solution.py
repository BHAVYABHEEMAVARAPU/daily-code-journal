class Solution:
    def findLucky(self, arr: List[int]) -> int:
        lar = -1
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        for num in arr:
            if freq[num] == num:
                lar = max(num, lar)

        return lar
