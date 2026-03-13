"""
Problem: 1. Two Sum
Link: https://leetcode.com/problems/two-sum/
Level: Easy
Topic: HashMap

Strategy:
Use a HashMap to store the value and its index. For each number,
calculate the 'complement' (target - current). If it exists in the map,
we found the pair.

Complexity:
- Time: $O(N)$
- Space: $O(N)$
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {} # val : index
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap:
                return [hashmap[complement], i]
            hashmap[nums[i]] = i
      # Return an empty list if no solution is found
      return []
