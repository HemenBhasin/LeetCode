class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        idx=haystack.find(needle)
        if idx!=-1:
            return idx
        if idx==-1:
            return -1    
        