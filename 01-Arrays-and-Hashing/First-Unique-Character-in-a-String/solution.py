class Solution:
    def firstUniqChar(self, s: str) -> int:
        l=list(s)
        k=''
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        for ch in s:
            if freq[ch]==1:
                k=ch
                break
        for i in range(len(l)):
            if l[i]==k:
                return i
        return -1

        
