class Solution:
    def nextLargerElement(self, arr):
        l = []

        for i in range(0, len(arr)):
            found = False

            for j in range(i + 1, len(arr)):
                if arr[j] > arr[i]:
                    l.append(arr[j])
                    found = True
                    break

            if not found:
                l.append(-1)

        return l
