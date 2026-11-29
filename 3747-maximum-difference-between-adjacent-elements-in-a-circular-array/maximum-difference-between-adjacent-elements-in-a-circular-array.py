class Solution:
    def maxAdjacentDistance(self, nums: List[int]) -> int:
        d=abs(nums[0]-nums[-1])
        for x in range(1,len(nums)):
            k=abs(nums[x]-nums[x-1])
            if k>d:
                d=k
        return d
        