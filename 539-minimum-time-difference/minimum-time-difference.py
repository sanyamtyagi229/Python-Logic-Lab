class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        a=[]
        for i in timePoints:
            j=int(i[0]+i[1])*60+int(i[3]+i[4])
            a.append(j)
        a.sort()
        ans=1440
        for i in range(1,len(a)):
            ans=min(ans,a[i]-a[i-1])
        ans=min(ans,1440-a[-1]+a[0])
        return ans