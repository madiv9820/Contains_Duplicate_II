"""
🎯 Problem:
Determine whether an array contains a duplicate value such that the two
occurrences are at most `k` indices apart.

🛣️ Approaches Included:
1️⃣ Searching    -> Brute Force 🔍 (Compare every possible pair)
2️⃣ SavingIndex  -> Hash Map ⚡ (Remember the last seen index)

💡 Goal:
Return `True` as soon as a valid nearby duplicate is found,
otherwise return `False`.
"""

from typing import List, DefaultDict
from collections import defaultdict

class Searching:
    """
    🐢 Brute Force Approach

    🔍 Compare every pair of elements and check:
        • Are the values equal?
        • Are they within `k` indices?

    📈 Time Complexity : O(n²)
    📦 Space Complexity: O(1)
    """

    def __init__(self, nums: List[int], k: int) -> None:
        self.__nums: List[int] = nums
        self.__k: int = k

    def apply(self) -> bool:
        n: int = len(self.__nums)

        # 🚶 Walk through every possible pair...
        for current in range(n - 1):
            for next in range(current + 1, n):

                # 🎯 Jackpot!
                # Same value and close enough.
                if (
                    self.__nums[current] == self.__nums[next]
                    and next - current <= self.__k
                ):
                    return True

        # 🚫 No nearby duplicates found.
        return False


class SavingIndex:
    """
    🚀 Hash Map Approach

    🧠 Store the latest index where each value was seen.
    Whenever the same value appears again, simply check
    how far apart the two indices are.

    📈 Time Complexity : O(n)
    📦 Space Complexity: O(n)
    """

    def __init__(self, nums: List[int], k: int) -> None:
        self.__nums: List[int] = nums
        self.__k: int = k

    def apply(self) -> bool:
        # 🗺️ Value ➜ Most recent index
        value_with_index: DefaultDict[int, int] = defaultdict(int)

        # 🚶 Process each element exactly once.
        for index, value in enumerate(self.__nums):

            # 👀 Seen this value before?
            if (
                value in value_with_index
                and index - value_with_index[value] <= self.__k
            ):
                # 🎉 Nearby duplicate discovered!
                return True

            # 📝 Update the latest location of this value.
            value_with_index[value] = index

        # 🌟 Every value kept a safe distance.
        return False
