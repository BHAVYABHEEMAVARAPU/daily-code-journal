
class Solution:
    def isPalindrome(self, x: int) -> bool:
        n = abs(x)
        rev = 0

        while n > 0:
            r = n % 10
            rev = rev * 10 + r
            n //= 10

        return rev == x
