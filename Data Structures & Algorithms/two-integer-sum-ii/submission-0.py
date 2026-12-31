class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        left = 0
        right = n-1
        while target != numbers[left]+numbers[right]:
            if target > numbers[left]+numbers[right]:
                left += 1
            else:
                right -= 1
        return [left+1, right+1]
