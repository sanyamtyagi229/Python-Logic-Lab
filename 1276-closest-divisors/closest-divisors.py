class Solution:
    def closestDivisors(self, num: int) -> list[int]:
        x=num+1
        y=num+2
        ans1=[0,0]
        ans2=[0,0]
        for i in range(1,int(sqrt(x))+1):
            if x%i==0:
                ans1[0]=i
                ans1[1]=x//i
        for j in range(1,int(sqrt(y))+1):
            if y%j==0:
                ans2[0]=j
                ans2[1]=y//j
        if (ans1[1]-ans1[0]> ans2[1]-ans2[0]):
            return ans2
        else:
            return ans1
