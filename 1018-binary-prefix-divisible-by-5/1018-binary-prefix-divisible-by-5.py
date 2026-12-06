class Solution:
    def prefixesDivBy5(self, nums: list[int]) -> list[bool]:
        ans=[]
        value=0
        for bit in nums:
            value = ( value * 2 + bit) % 5
            ans.append(value==0)
        return ans    
        