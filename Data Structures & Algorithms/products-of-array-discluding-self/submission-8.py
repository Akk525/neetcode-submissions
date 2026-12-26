class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        prefixSum = 1
        for i in range(len(nums)):
            prefix[i] = prefixSum
            prefixSum = prefixSum * nums[i]
        
        suffixSum = 1
        for i in range(len(nums) - 1, -1, -1):
            suffix[i] = suffixSum
            suffixSum = suffixSum * nums[i]
        
        for i in range(len(suffix)):
            prefix[i] *= suffix[i]
        
        return prefix