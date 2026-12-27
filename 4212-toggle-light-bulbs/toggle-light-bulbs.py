class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        dic={}
        bulbs.sort()
        for x in bulbs:
            if x in dic:
                dic[x]+=1
            else:
                dic[x]=1
        s=[]
        for x,c in dic.items():
            if c%2!=0:
                s.append(x)
        return s

        