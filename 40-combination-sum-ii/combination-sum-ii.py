from typing import List


class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        subset = []
        nums.sort()

        def backtrack(start, s):
            if s == target:
                ans.append(subset.copy())
                return
            if s > target:
                return
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                subset.append(nums[i])
                backtrack(i + 1, s + nums[i])
                subset.pop()

        backtrack(0, 0)
        return ans