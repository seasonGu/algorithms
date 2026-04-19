"""
GroupAnagrams -

Author: guxiren
Date: 2026/4/19
"""
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        seen = {}
        for s in strs:
            key = "".join(sorted(s))
            if key in seen:
                seen[key].append(s)
            else:
                seen[key] = [s]
        for key in seen:
            res.append(seen[key])
        return res