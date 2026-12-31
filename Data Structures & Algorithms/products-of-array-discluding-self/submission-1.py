class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]*len(nums)
        suffix = [1]*len(nums)
        final = []
        for i in range(len(nums)):
            if i == 0:
                continue
            if i == 1:
                prefix[i] = nums[i-1]
                suffix[len(nums)-2] = nums[len(nums)-1]
                continue
            prefix[i] = nums[i-1] * prefix[i-1] 
            suffix[len(nums)-i-1] = nums[len(nums)-i+1-1] * suffix[len(nums)-i+1-1]
        for i in range(len(nums)):
            final.append(prefix[i]*suffix[i])
        return final