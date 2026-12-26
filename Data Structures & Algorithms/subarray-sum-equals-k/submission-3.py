class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        prefix = {0:1}
        runningSum = 0

        for num in nums:
            runningSum += num
            diff = runningSum - k

            if diff in prefix:
                res += prefix[diff]
            
            prefix[runningSum] = prefix.get(runningSum, 0) + 1
        
        return res