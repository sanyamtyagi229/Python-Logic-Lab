class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        n=len(nums)
        left=0
        right=0
        prefix=[0]*n
        prefix[0]=nums[0]
        for i in range(1,n):
            prefix[i]=prefix[i-1]+nums[i]
        ts=prefix[-1]
        for i in range(n):
            if i>0:
                left=prefix[i-1]
            else:
                left=0
            right=ts-prefix[i]
            if right==left:
                return i
        return-1