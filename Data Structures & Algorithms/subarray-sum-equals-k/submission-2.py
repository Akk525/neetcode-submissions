class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        currentSum = 0
        prefixSum = {0: 1}

        for num in nums:
            currentSum += num
            diff = currentSum - k

            if diff in prefixSum:
                res += prefixSum[diff]
            
            prefixSum[currentSum] = prefixSum.get(currentSum, 0) + 1

        return res