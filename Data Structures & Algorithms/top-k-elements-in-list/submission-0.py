from collections import Counter
class Solution:
  def topKFrequent(self, nums: list[int], k: int) -> list[int]:
    count = Counter(nums)
    sorted_elements = sorted(
        count.keys(), key=lambda x: count[x], reverse=True
    )
    return sorted_elements[:k]