class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        L = [1] * n
        R = [1] * n

        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            L[i] = (L[i - 1] + 1) if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 2

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            R[i] = (R[i + 1] + 1) if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 2

        ans = max(max(L), max(R))

        for i in range(n):
            if i > 0:
                ans = max(ans, L[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, R[i + 1] + 1)
            if 0 < i < n - 1 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                left_cnt = L[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                right_cnt = R[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, left_cnt + right_cnt + 1)

        return ans