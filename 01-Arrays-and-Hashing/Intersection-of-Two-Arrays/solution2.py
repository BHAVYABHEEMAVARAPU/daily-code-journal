class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        l=[]
        i=0
        n1=list(set(nums1))
        n2=set(nums2)
        while i <len(n1):
            if n1[i] in n2 :
                l.append(n1[i])
            i+=1
        return l
        
