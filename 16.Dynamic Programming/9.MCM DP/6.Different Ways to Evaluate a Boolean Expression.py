"""
Different Ways to Evaluate a Boolean Expression

You are given a string expr consisting of the characters

'T' — represents true

'F' — represents false

'&' — the logical AND operator

'|' — the logical OR operator

'^' — the logical XOR (exclusive-or) operator

expr is guaranteed to follow the pattern operand operator operand operator …
operand (i.e. it always starts and ends with an operand and no two operators are
adjacent).

Return the number of distinct ways to fully parenthesize expr such that the
whole expression evaluates to true.

Because the answer can be very large, return it modulo 10^9+7.

Example 1:
    Input: expr = "T|T&F^T"
    Output: 4
    Explanation:
        The expression can be parenthesized as follows (✓ marks variants that
        evaluate to true):
        1. ((T|T)&(F^T)) ✓
        2. (T|(T&(F^T))) ✓
        3. (((T|T)&F)^T) ✓
        4. (T|((T&F)^T)) ✓
        5. ((T|(T&F))^T) → false
        6. (T|T)&F^T → false
        Therefore 4 distinct parenthesizations evaluate to true.

Example 2:
    Input: expr = "T^F|F"
    Output: 2
    Explanation:
        Two parenthesizations evaluate to true:
        • ((T ^ F) | F)
        • (T ^ (F | F))

Constraints:
    1 <= expr.length <= 100
    expr[i] is 'T', 'F', '&', '|', or '^'.
    Operands ('T' or 'F') and operators alternate, so expr always has odd
        length.
    The answer fits in a signed 32-bit integer.

Worked example:
    1. For "T|F&T", evaluate "(T|F)&T" and "T|(F&T)".
    2. Both parenthesizations are true, so the answer is 2.

Source:
https://takeuforward.org/prep-hub/strivers-a2z-dsa-sheet
Dynamic Programming / MCM DP
"""

# =====================================================
# Brute Force:
# Approach: Scan candidates directly.
# Pattern: A direct scan is practical when the candidate set is small.


class SolutionBruteForce:
    """
    Steps:
    - Use recursion to consider every operator in the expression as a potential
      split point.
    - For each split, recursively compute the number of ways the left and right
      sub-expressions evaluate to true and false.
    - Combine these counts according to the operator.

    Related: Minimum cost to cut the stick.
    """

    MOD = 10**9 + 7

    # Function to count ways to parenthesize expression to True
    def countTrue(self, s: str) -> int:
        memo = {}
        return self.solve(s, 0, len(s)-1, True, memo)

    # Recursive helper function with memoization
    def solve(self, s, i, j, isTrue, memo):
        # Base case: single operand
        if i == j:
            return (
                1 if (s[i]=='T' and isTrue) or (s[i]=='F' and not isTrue) else 0
            )

        # Memo key
        key = f"{i}_{j}_{isTrue}"
        if key in memo:
            return memo[key]

        ways = 0
        # Iterate over operators
        for k in range(i+1, j, 2):
            op = s[k]
            leftTrue = self.solve(s, i, k-1, True, memo)
            leftFalse = self.solve(s, i, k-1, False, memo)
            rightTrue = self.solve(s, k+1, j, True, memo)
            rightFalse = self.solve(s, k+1, j, False, memo)

            # Combine based on operator
            if op=='&':
                ways += (
                    (leftTrue*rightTrue if isTrue else leftTrue*rightFalse +
                    leftFalse*rightTrue + leftFalse*rightFalse)
                )
            elif op=='|':
                ways += (
                    (leftTrue*rightTrue + leftTrue*rightFalse +
                    leftFalse*rightTrue if isTrue else leftFalse*rightFalse)
                )
            elif op=='^':
                ways += (
                    (leftTrue*rightFalse + leftFalse*rightTrue if isTrue else
                    leftTrue*rightTrue + leftFalse*rightFalse)
                )

            ways %= self.MOD

        memo[key] = ways
        return ways

# TC: O(n^3).
# SC: O(n^2).

# =====================================================
# Optimal:
# Approach: Count true and false outcomes for every split at an operator.
# Pattern: Each split combines the two sides according to its truth table.


class Solution:
    """
    Steps:
    - Initialize two 2D DP tables, dpTrue[i][j] and dpFalse[i][j], to store the
      number of ways the substring s[i..j] evaluates to true and false
      respectively.
    - Fill the base cases for substrings of length 1 (single operands): set 1 if
      'T' or 'F', 0 otherwise.
    - Iterate over all lengths of substrings from 2 to n, and for each
      substring, consider all possible partitions at operator positions.

    Related: Minimum cost to cut the stick.
    """

    # Function to count total ways expression evaluates to True
    def countTrue(self, s: str) -> int:
        # Length of the expression
        n = len(s)

        # dpTrue[i][j] → number of ways s[i..j] can evaluate to True
        dpTrue = [[0] * n for _ in range(n)]

        # dpFalse[i][j] → number of ways s[i..j] can evaluate to False
        dpFalse = [[0] * n for _ in range(n)]

        # Modulo value
        MOD = 10**9 + 7

        # Base case: single operand
        for i in range(0, n, 2):
            dpTrue[i][i] = 1 if s[i] == 'T' else 0
            dpFalse[i][i] = 1 if s[i] == 'F' else 0

        # Process substrings of increasing length (>= 3)
        for length in range(3, n + 1, 2):
            for i in range(0, n - length + 1, 2):
                j = i + length - 1
                dpTrue[i][j] = dpFalse[i][j] = 0

                for k in range(i + 1, j, 2):
                    op = s[k]
                    lt, lf = dpTrue[i][k - 1], dpFalse[i][k - 1]
                    rt, rf = dpTrue[k + 1][j], dpFalse[k + 1][j]

                    if op == '&':
                        dpTrue[i][j] = (dpTrue[i][j] + lt * rt) % MOD
                        dpFalse[i][j] = (
                            (dpFalse[i][j] + lt * rf + lf * rt + lf * rf) % MOD
                        )
                    elif op == '|':
                        dpTrue[i][j] = (
                            (dpTrue[i][j] + lt * rt + lt * rf + lf * rt) % MOD
                        )
                        dpFalse[i][j] = (dpFalse[i][j] + lf * rf) % MOD
                    elif op == '^':
                        dpTrue[i][j] = (dpTrue[i][j] + lt * rf + lf * rt) % MOD
                        dpFalse[i][j] = (
                            (dpFalse[i][j] + lt * rt + lf * rf) % MOD
                        )

        return dpTrue[0][n - 1]

# TC: O(n³).
# SC: O(n²).
