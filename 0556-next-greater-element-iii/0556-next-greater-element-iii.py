class Solution:
    def nextGreaterElement(self, n: int) -> int:
        nums = list(str(n))
        length = len(nums)
        i = length - 2

        while i >= 0 and nums[i] >= nums[i+1]:
            i -= 1
        if i == -1:
                return -1
        j = length -1
        while nums[j] <= nums[i]:
                j -= 1
        nums[i] , nums[j] = nums[j] , nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])
        result = int(''.join(nums))

        # Check 32-bit integer limit
        if result > 2**31 - 1:
                return -1

        return result