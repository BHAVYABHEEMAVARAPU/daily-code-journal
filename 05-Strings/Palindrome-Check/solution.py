class Solution:    
    def palindromeCheck(self, s):
        if s[::-1] == s:
            return True
        return False
