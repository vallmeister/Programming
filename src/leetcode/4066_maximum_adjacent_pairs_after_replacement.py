from collections import defaultdict


class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        pairs_count = defaultdict(int)
        pairs_count[-1] = 0
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                ans += 1
            else:
                a, b = min(nums[i], nums[i + 1]), max(nums[i], nums[i + 1])
                pairs_count[(a, b)] += 1
        return ans + max(pairs_count.values())
