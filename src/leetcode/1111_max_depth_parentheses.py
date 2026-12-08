class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        ans = []
        a = 0
        b = 0
        for c in seq:
            if c == '(':
                if a >= b:
                    b += 1
                    ans.append(0)
                else:
                    a += 1
                    ans.append(1)
            else:
                if a >= b:
                    a -= 1
                    ans.append(1)
                else:
                    b -= 1
                    ans.append(0)
        return ans


s = Solution()
print(s.maxDepthAfterSplit(seq="(()())"))
print(s.maxDepthAfterSplit(seq="()(())()"))
