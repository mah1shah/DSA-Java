class Solution(object):
    def __init__(self):
        self.d={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        sum=0
        for i in range(len(s)):
            if(i+1<len(s))and(self.d[s[i]]<self.d[s[i+1]]):
                sum-=self.d[s[i]]
            else:
                sum+=self.d[s[i]]
        return sum
        