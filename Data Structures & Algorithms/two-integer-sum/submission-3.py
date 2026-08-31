class Solution:

  def twoSum(self, nums: list[int], target: int) -> list[int]:
    ls = [(val, i) for i, val in enumerate(nums)]
    ls.sort()

    st = 0
    ed = len(nums) - 1

    while st < ed:
      current_sum = ls[st][0] + ls[ed][0]
      if current_sum == target:
        return [min(ls[st][1], ls[ed][1]),max(ls[st][1],ls[ed][1])]
      elif current_sum > target:
        ed -= 1
      else:
        st += 1

    return []