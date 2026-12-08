from heapq import heappush, heappop, heapify


class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        n = len(nums1)
        diffs = [abs(nums1[i] - nums2[i]) for i in range(n)]
        heap = [(-diff, i) for i, diff in enumerate(diffs) if diff != 0]
        heapify(heap)
        k = k1 + k2

        def push_diff(idx):
            diff = -diffs[idx]
            if diff != 0:
                heappush(heap, (diff, i))

        while k > 0 and heap:
            max_diff, i = heappop(heap)
            max_diff = -max_diff
            if not heap:
                subtract = min(max_diff, k)
                diffs[i] -= subtract
                k -= subtract
                push_diff(i)
            else:
                second_greatest_diff = -heap[0][0]
                subtract = min(max_diff - second_greatest_diff + 1, k)
                diffs[i] -= subtract
                k -= subtract
                push_diff(i)

        return sum(diff ** 2 for diff in diffs)


s = Solution()
print(s.minSumSquareDiff(nums1=[1, 2, 3, 4], nums2=[2, 10, 20, 19], k1=0, k2=0))
print(s.minSumSquareDiff(nums1=[1, 4, 10, 12], nums2=[5, 8, 6, 9], k1=1, k2=1))
print(s.minSumSquareDiff(nums1=[7, 5, 0, 12, 14], nums2=[7, 5, 0, 12, 14], k1=2, k2=9))
