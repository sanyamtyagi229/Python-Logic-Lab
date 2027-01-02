class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for x in s:
            if x in "0123456789":
                a.append(int(x))
        p=set(a)
        b=[]
        for x in p:
            b.append(x)
        if len(b)<2:
            return -1
        else:
            b.sort()
            return b[-2]