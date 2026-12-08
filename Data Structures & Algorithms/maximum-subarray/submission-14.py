class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        max_sum = float("-inf")

        total = 0

        for n in nums:
            if n > total and total < 0:
                total = n
            else:
                total+=n

            max_sum = max(max_sum,total)

        return max_sum

        