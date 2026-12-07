class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
       freq = []
       for i in nums:
          freq.append(nums.count(i))
       max_freq = max(freq)
       total = 0
       for i in nums:
          if nums.count(i) == max_freq:
             total += 1
       return total


