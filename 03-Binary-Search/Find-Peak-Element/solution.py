
class Solution:
    def findPeakElement(self, arr):
        n = len(arr)

        if n == 0:
            return -1
        if n == 1:
            return 0

        for i in range(n):
            if i == 0:
                if arr[0] > arr[1]:
                    return 0
            elif i == n - 1:
                if arr[n - 1] > arr[n - 2]:
                    return n - 1
            else:
                if arr[i] > arr[i - 1] and arr[i] > arr[i + 1]:
                    return i

        return -1
