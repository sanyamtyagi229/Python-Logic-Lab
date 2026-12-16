class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        num_set = set(nums)
        p = []
        n = len(nums) 
        for i in range(1, n + 1):
            if i not in num_set:
                p.append(i)
                
        return p