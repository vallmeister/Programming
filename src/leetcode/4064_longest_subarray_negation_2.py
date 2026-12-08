class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        first_index = [-1] * k
        last_index = [-1] * k

        first_index[0] = 0
        prefix = 0
        remainder_indices = [[] for _ in range(k)]
        for i, num in enumerate(nums):
            prefix += num
            prefix %= k

            if first_index[prefix] == -1:
                first_index[prefix] = i + 1

            last_index[prefix] = i + 1
            remainder_indices[(2 * num) % k].append(i)

        ans = 0

        # Without negation
        for residual in range(k):
            ans = max(ans, last_index[residual] - first_index[residual])

        # Exactly one negation
        for left in range(k):
            if first_index[left] == -1:
                continue
            for right in range(k):
                if left == right or last_index[right] == -1 or first_index[left] > last_index[right]:
                    continue
                two_x = (right - left) % k
                if self.bin_search(remainder_indices[two_x], first_index[left], last_index[right]):
                    ans = max(ans, last_index[right] - first_index[left])

        return ans

    def bin_search(self, indices, lower, upper):
        if not indices:
            return False
        i, j = 0, len(indices) - 1
        while i <= j:
            mid = (i + j) // 2
            index = indices[mid]
            if lower <= index < upper:
                return True
            elif index < lower:
                i = mid + 1
            elif index >= upper:
                j = mid - 1
        return False


s = Solution()
print(s.longestSubarray(nums=[4, 1, 2], k=3))
print(s.longestSubarray(nums=[5, 3, 4], k=7))
print(s.longestSubarray(nums=[2, 2, 5], k=6))
print(s.longestSubarray(nums=[-4, 13], k=6))
