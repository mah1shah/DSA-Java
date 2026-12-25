class Solution(object):
    def isPalindrome(self, x):
        temp=x
        s=0
        while(x>0):
            r=x%10
            s=(s*10)+r
            x=x//10
        if(temp==s):
            return True
        else:
            return False
obj=Solution()
print(obj.isPalindrome(1221))
        