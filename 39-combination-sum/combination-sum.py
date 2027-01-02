from typing import List

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        subset = []

        def backtrack(i, s):
            if s > target or i == len(nums):
                return
            if s == target:
                ans.append(subset.copy())
                return
            subset.append(nums[i])
            backtrack(i, s + nums[i])  
            subset.pop()
            backtrack(i + 1, s)        

        backtrack(0, 0)
        return ans