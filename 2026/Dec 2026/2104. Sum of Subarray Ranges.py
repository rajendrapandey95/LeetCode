class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                lo = min(nums[i: j + 1])
                hi = max(nums[i: j + 1])
                ans += hi - lo

        return ans
