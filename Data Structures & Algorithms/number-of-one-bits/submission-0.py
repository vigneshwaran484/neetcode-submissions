class Solution:
    def hammingWeight(self, n: int) -> int:
        count=0
        while(n!=0):
            d=n & 1
            n >>=1
            if d==1:
                count+=1
        return count