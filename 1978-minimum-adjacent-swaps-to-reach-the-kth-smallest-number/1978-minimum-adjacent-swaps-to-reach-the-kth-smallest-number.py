class Solution:
    def getMinSwaps(self, num: str, k: int) -> int:
        target = list(num)
        for _ in range(k):
            i = len(target) - 2

            while i >= 0 and target[i] >= target[i + 1]:
                 i -= 1
            j = len(target) - 1
            while target[j] <= target[i]:
                j -= 1

            target[i] , target[j] = target[j] , target[i]
            target[i + 1:] = reversed(target[i + 1:])
        original = list(num)
        swaps = 0 
        for i in range (len(original)):
            if original[i] == target[i]:
                continue
            j = i
            while original[j] != target[i]:
                 j += 1
            while j > i:
                original[j] , original[j - 1] = original[j -1], original[j]
                swaps += 1
                j -= 1
        return swaps
