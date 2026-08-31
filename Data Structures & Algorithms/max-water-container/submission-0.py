class Solution:
    def maxArea(self, heights: List[int]) -> int:
        mx=0
        st=0
        ed=len(heights)-1
        while(st<ed):
            dist=ed-st
            val=min(heights[st],heights[ed])*dist
            mx=max(mx,val)
            if(heights[st]<heights[ed]):
                st+=1
            else:
                ed-=1
        return mx