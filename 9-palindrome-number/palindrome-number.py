class Solution:
    def isPalindrome(self, x: int) -> bool:
        a=x
        rev=0
        while a>0:
            d=a%10
            rev=rev*10+d
            a=a//10
        return rev==x
        
        