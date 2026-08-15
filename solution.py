"""
Problem:
Partition Equal Subset Sum

Difficulty:
Medium

Approach:
0/1 Knapsack Dynamic Programming

Time Complexity:
O(n × target)

Space Complexity:
O(target)
"""


class Solution:

    def canPartition(self, nums):

        total = sum(nums)

        if total % 2 != 0:
            return False

        target = total // 2

        dp = [False] * (target + 1)

        dp[0] = True

        for num in nums:

            for current in range(target, num - 1, -1):

                dp[current] = dp[current] or dp[current - num]

        return dp[target]


if __name__ == "__main__":

    nums = [1, 5, 11, 5]

    solution = Solution()

    print(solution.canPartition(nums))
