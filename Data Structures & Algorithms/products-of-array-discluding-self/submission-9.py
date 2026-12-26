class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)

        prefixSum = 1
        for i in range(len(nums)):
            prefix[i] = prefixSum
            prefixSum = prefixSum * nums[i]
        
        suffixSum = 1
        for i in range(len(nums) - 1, -1, -1):
            prefix[i] *= suffixSum
            suffixSum = suffixSum * nums[i]
        
        return prefix