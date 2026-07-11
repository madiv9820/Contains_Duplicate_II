from typing import List
from approaches import Searching, SavingIndex

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # 🐢 Approach 1: Check every possible pair.
        # approach_01: Searching = Searching(nums=nums, k=k)
        # ans_01: bool = approach_01.apply()

        # ⚡ Approach 2: Remember the last index of every value.
        approach_02: SavingIndex = SavingIndex(nums=nums, k=k)
        ans_02: bool = approach_02.apply()

        # 🚀 Optimal solution.
        return ans_02