class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        l=[]
        k=sorted(nums)
        for i in range(len(nums)):
            if k[i]==target:
                l.append(i)
        return l
        
