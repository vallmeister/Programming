from math import sqrt


class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        sorted_nums = list(sorted(nums))
        ans = 0

        # TODO: find faster algorithm to check if list is sublist of other list (KMP?)
        def check(k):
            for j in range(n // k):
                original = nums[j * k: (j + 1) * k]
                target = 2 * sorted_nums[j * k: (j + 1) * k]
                for start in range(k):
                    if all(left == right for left, right in zip(original, target[start:start + k])):
                        break
                else:
                    return False
            return True

        for i in range(1, int(sqrt(n)) + 1):
            if n % i == 0:
                if check(i):
                    ans += i
                if i != n // i and check(n // i):
                    ans += n // i

        return ans


s = Solution()
print(s.sortableIntegers([3, 1, 2]))
print(s.sortableIntegers([7, 6, 5]))
print(s.sortableIntegers([5, 8]))
