class Solution:
    def power(self, base, exponent):
        mul=1
        if exponent==0:
            if base!=0:
                return 1
        while exponent>0:
            mul*=base
            exponent-=1
        return mul
        # Your code goes here
        pass
