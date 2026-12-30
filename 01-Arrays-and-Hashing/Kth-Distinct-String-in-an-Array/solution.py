class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq={}
        l=1
        for word in arr:
            freq[word]=freq.get(word,0)+1
        for word in arr:
            if freq[word]==1:
                if l==k:
                    return word
                else:
                    l+=1
        return ""        
