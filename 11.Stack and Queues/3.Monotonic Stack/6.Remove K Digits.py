"""
Remove K Digits

Given a string nums representing a non-negative integer, and an integer k, find
the smallest possible integer after removing k digits from num.

Note: If removing k digits deletes all digits, return "0". The result must be a
valid non-negative integer without leading zeros.

Example 1:
    Input: nums = "541892", k = 2
    Output: "1892"
    Explanation: Removing the two digits 5 and 4 yields the smallest number,
        1892.

Example 2:
    Input: nums = "1002991", k = 3
    Output: "21"
    Explanation: Remove the three digits 1(leading one), 9, and 9 to form the
        new number 21(Note that the output must not contain leading zeroes)
        which is the smallest.

Constraints:
    1 <= k <= nums.length <= 10^4
    nums consists of only digits.
    nums does not have any leading zeros except for the zero itself.

Worked example:
    1. For "24319" with k = 2, reading 3 removes the earlier 4.
    2. Reading 1 removes 3 and uses the last deletion.
    3. The remaining digits are 2, 1, and 9. Return "219".

Source:
https://takeuforward.org/practice/dsa/remove-k-digits
"""

# =====================================================
# Solution:
# Approach: Use a greedy digit stack and trim remaining deletions from the end.
# Pattern: A smaller earlier digit matters more than a smaller later digit.


class Solution:
    """
    Steps:
    - Pop larger previous digits while deletions remain, then push the current
      digit.
    - Delete leftover digits at the end and strip leading zeros from the result.

    Related: Asteroid Collision.
    """

    # Function to find the smallest possible
    # integer after removing k digits
    def removeKdigits(self, nums: str, k: int) -> str:

        st = [] # Stack

        # Traverse on the given string
        for digit in nums:

            # Pop last digits (when possible)
            # if a smaller digit is found
            while st and k > 0 and st[-1] > digit:
                st.pop() # Pop the last digit
                k -= 1 # Decrement K by 1

            # Push the current digit
            st.append(digit)

        # If more digits can be removed
        while st and k > 0:
            st.pop() # Pop the last added digits
            k -= 1 # Decrement K by 1

        # Handling edge case
        if not st:
            return "0"

        # To store the result
        res = ""

        # Adding digits in stack to result
        while st:
            res += st.pop()

        # Trimming the zeroes at the back
        res = res.rstrip('0')

        # Reverse to get the actual number
        res = res[::-1]

        # Edge case
        if not res:
            return "0"

        # Return the stored result
        return res

# TC: O(N).
# SC: O(N).
