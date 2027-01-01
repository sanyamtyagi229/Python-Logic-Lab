class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        y=x
        s=0
        while y>0:
            d=y%10
            s=s+d
            y=y//10
        if x%s==0:
            return s
        else:
            return -1
        