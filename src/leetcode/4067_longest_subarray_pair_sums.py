from collections import defaultdict
from typing import List


class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        left = ans = 0
        freq = defaultdict(int)

        def is_valid(x, l, r):
            for i in range(l, r):
                a = nums[i]
                if a == x - a and freq[x - a] >= 2:
                    return False
                elif a != x - a and freq[x - a] > 0 or freq[a + x] > 0:
                    return False
            return True

        for right, num in enumerate(nums):
            while not is_valid(num, left, right):
                freq[nums[left]] -= 1
                left += 1
            freq[num] += 1
            ans = max(ans, right - left + 1)
        return ans


s = Solution()
print(s.maxSubarray(nums=[2, 3, 5, 3, 2, 1]))
print(s.maxSubarray(nums=[3, 4, 5, 6]))
