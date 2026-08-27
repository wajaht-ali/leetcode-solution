# ────────────────────────────────────────────────────────────
# Problem   : 0001. Two Sum
# URL       : https://leetcode.com/problems/two-sum/
# Difficulty: Easy
# Tags      : Array, Hash Table
#
# Runtime   : 1754 ms
# Memory    : 19.8 MB
# Language  : Python3
# Submitted : 2026-08-27T14:11:29.891Z
#
# Examples
# ────────
# Example 1:
#
# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
#
# Example 2:
#
# Input: nums = [3,2,4], target = 6
# Output: [1,2]
#
# Example 3:
#
# Input: nums = [3,3], target = 6
# Output: [0,1]
#
# Constraints
# ───────────
# Constraints:
#
# • 2 <= nums.length <= 10^4
#
# • -10^9 <= nums[i] <= 10^9
#
# • -10^9 <= target <= 10^9
#
# • Only one valid answer exists.
#
# ────────────────────────────────────────────────────────────

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)-1):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]