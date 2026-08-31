class Solution:
    def twoSum(self, num: List[int], target: int) -> List[int]:
        st=0
        ed=len(num)-1
        while(st<ed):
            ct=num[st]+num[ed]
            if ct==target:
                return[st+1,ed+1]
            elif ct>target:
                ed-=1
            else:
                st+=1
