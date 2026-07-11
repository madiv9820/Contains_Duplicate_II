# [🕵️ Nearby Duplicate Detective](https://leetcode.com/problems/contains-duplicate-ii/description/?envType=study-plan-v2&envId=top-interview-150)

You're given an array of integers **`nums`** and an integer **`k`**. Your task is to determine whether **the same number appears more than once** such that the two occurrences are **at most `k` indices apart**. 📏

Here's what you need to check:
- 🔍 Find two **different indices** that contain the **same value**.
- 📍 Measure the distance between their indices.
- ✅ If the distance is **less than or equal to `k`**, return **`true`**.
- ❌ Otherwise, return **`false`**.

Think of **`k`** as the **maximum number of steps** you're allowed to travel through the array to find a matching number. If the duplicate is close enough, you've cracked the case! 🕵️✨

### 📝 Examples
- **✅ Example 1** <br>
**Input:**  **`nums = [1, 2, 3, 1]`**, **`k = 3`** <br>
**Output:** **`true`** <br>
💡 The value **`1`** appears at indices **`0`** and **`3`**. Their distance is **`3`**, which is within the allowed limit.

- **✅ Example 2** <br>
**Input:**  **`nums = [1, 0, 1, 1]`**, **`k = 1`** <br>
**Output:** **`true`** <br>
💡 The last two **`1s`** are at indices **`2`** and **`3`**. Their distance is **`1`**, so the condition is satisfied.

- **❌ Example 3** <br>
**Input:**  **`nums = [1, 2, 3, 1, 2, 3]`**, **`k = 2`** <br>
**Output:** **`false`** <br>
💡 Although every number appears twice, each duplicate is **more than `2` indices apart**, so no valid pair exists.

### 📌 Constraints
- 📏 **`1 <= nums.length <= 10⁵`**
- 🔢 **`-10⁹ <= nums[i] <= 10⁹`**
- 🎯 **`0 <= k <= 10⁵`**
---

### 🐢 Approach 1: Brute Force

#### 💡 Intuition
Imagine checking every possible pair of numbers in the array. 🔍

For each element, look at every element that comes after it:
- If both values are the same, measure how far apart they are. 📏
- If their index difference is at most **`k`**, you've found a valid nearby duplicate! 🎉
- Otherwise, keep searching.

Although simple and easy to understand, this approach performs many unnecessary comparisons, making it slow for large arrays. 🐢

#### 🚶 Steps
1. Iterate through every element in the array.
2. Compare it with every element that comes after it.
3. If the values match:
    - Calculate the distance between their indices.
    - If the distance is ≤ **`k`**, return **`True`**.
4. If no valid pair is found after checking all pairs, return **`False`**.

#### 📝 Pseudocode
```
for each current index:
    for each next index after current:
        if values are equal:
            if index difference <= k:
                return True

return False
```

#### ⏱️ Complexities
- **Time Complexity: `O(n²)` 📈**, Every pair of elements may need to be compared.
- **Space Complexity: `O(1)` 📦**, Only a few variables are used.

### 🚀 Approach 2: Hash Map (Last Seen Index)

#### 💡 Intuition
Instead of repeatedly searching the array, **remember where each number was last seen**. 🧠

As you move through the array:
- 👀 If the current number has been seen before, calculate the distance from its previous occurrence.
- 📏 If that distance is at most **`k`**, you've found a nearby duplicate.
- 📝 Otherwise, update its latest position and continue.

This allows every element to be processed only once, making the solution much more efficient. ⚡

#### 🚶 Steps
1. Create a hash map to store each value's latest index.
2. Traverse the array from left to right.
3. For each value:
    - If it already exists in the hash map:
        - Compute the distance between the current index and the stored index.
        - If the distance is ≤ **`k`**, return **`True`**.
    - Update the hash map with the current index.
4. If the traversal finishes without finding a valid pair, return **`False`**.

#### 📝 Pseudocode
```
create an empty hash map

for each value and its index:
    if value exists in hash map:
        if current index - stored index <= k:
            return True

    store/update current index for the value

return False
```

#### ⏱️ Complexities
- **Time Complexity: `O(n)` ⚡**, Each element is visited exactly once, and hash map operations take constant time on average.
- **Space Complexity: `O(n)` 📦**, In the worst case, every element is unique and stored in the hash map.
---