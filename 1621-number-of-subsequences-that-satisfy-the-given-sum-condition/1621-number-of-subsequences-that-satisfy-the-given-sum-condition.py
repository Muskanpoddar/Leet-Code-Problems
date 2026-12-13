class Solution:
    def numSubseq(self, nums: list[int], target: int) -> int:
        MOD = 10**9 + 7

        nums.sort()
        left =0
        right = len(nums) -1

        ans = 0

        power = [1] * len(nums)

        for i in range(1, len(nums)):
            power[i] = (power[i - 1] * 2) % MOD
        while left <= right:
            if nums[left] + nums[right] <= target:
                ans = (ans + power[right - left]) % MOD
                left += 1
            else:
                right -= 1
        return ans