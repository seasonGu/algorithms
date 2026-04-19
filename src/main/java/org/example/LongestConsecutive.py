"""
LongestConsecutive -

Author: guxiren
Date: 2026/4/19
"""
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        res = 0
        for n in nums:
            if n - 1 not in nums:
                m = n + 1
                while m in nums:
                    m += 1
                res = max(res, m - n)
        return res