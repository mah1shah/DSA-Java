class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        self.l=[]
        for i in s.split():
            # word=i.split()
            self.l.append(i)
        l=len(self.l[-1])
        return l
        