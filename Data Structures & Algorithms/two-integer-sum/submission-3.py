class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, item in enumerate(nums):
            if target - item in seen.keys():
                return [seen[target-item], i]
            seen[item] = i
         
