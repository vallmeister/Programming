class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ans = n = len(nums)
        right = sum(nums)
        min_avg_diff = right + 1
        left = 0
        for i, num in enumerate(nums):
            left += num
            right -= num
            avg_diff = abs(left // (i + 1) - right // max(1, n - i - 1))
            if avg_diff < min_avg_diff:
                min_avg_diff = avg_diff
                ans = i

        return ans


s = Solution()
print(s.minimumAverageDifference(nums=[2, 5, 3, 9, 5, 3]))
print(s.minimumAverageDifference([0]))
