class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        prefixSum = {0: 1}
        runingSum = 0

        for num in nums:
            runingSum += num
            diff = runingSum - k

            if diff in prefixSum:
                res += prefixSum[diff]

            prefixSum[runingSum] = prefixSum.get(runingSum, 0) + 1

        return res