class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        seen=set(nums)
        for x in nums:
            rev=0
            y=x
            while(y!=0):
                d=y%10
                rev=rev*10+d
                y=y//10
            if rev in seen:
                continue
            else:
                return x
        return -1


        