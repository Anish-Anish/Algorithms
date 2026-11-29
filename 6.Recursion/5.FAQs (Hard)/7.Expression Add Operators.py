"""
Expression Add Operators

Given a string num consisting of only digits and an integer target. Return all
possibilities to insert the binary operators '+' , '*' , '-' between the digits
of string nums, such that resultant expression evaluates to target value.

Note that operands in returned expression should not contain leading zeros.

Note that the given number can consist of multiple digits.

Example 1:
    Input: num = "123", target = 6
    Output: ["1*2*3" , "1+2+3"]
    Explanation:
        Both "1*2*3" and "1+2+3" evaluate to 6.

Example 2:
    Input: num = "0232", target = 8
    Output: ["0+2*3+2" , "0+2+3*2"]
    Explanation:
        Both "0+2*3+2" and "0+2+3*2" evaluate to 8.

Constraints:
    1 <= num.length <= 10
    num consist of only digits
    -2^31 <= target <= 2^31 - 1

Worked example:
    1. For digits "232" and target 8, the branch "2+3" has value 5 and last term
       3.
    2. Appending "*2" replaces 3 with 6. The new value is 5 - 3 + 6 = 8.

Source: https://takeuforward.org/practice/dsa/expression-add-operators
"""

# =====================================================
# Brute:
# Approach: Generate expressions by backtracking and evaluate each at the end.
# Pattern: Enumerate operand splits and operators before evaluating.


class SolutionBrute:
    """
    Steps:
    - Choose each legal operand length, stopping on multi-digit leading zeros.
    - Try the three operators at each boundary after the first operand.
    - Evaluate each complete expression with multiplication precedence.

    Related: Combination Sum.
    """


    # Public function generating expressions for given target
    def addOperators(self, s: str, target: int):
        # Store results
        self.res = []

        # If input empty, return empty list
        if not s:
            return self.res

        # Begin backtracking with empty expression
        self.backtrack(s, target, 0, "")
        return self.res

    # Backtracking to build expressions
    def backtrack(self, num, target, pos, expr):
        n = len(num)

        if pos == n:
            if self.evaluate(expr) == target:
                self.res.append(expr)
            return

        for end in range(pos, n):
            if end > pos and num[pos] == '0':
                break

            part = num[pos:end + 1]

            if pos == 0:
                self.backtrack(num, target, end + 1, part)
            else:
                self.backtrack(num, target, end + 1, expr + "+" + part)
                self.backtrack(num, target, end + 1, expr + "-" + part)
                self.backtrack(num, target, end + 1, expr + "*" + part)

    # Evaluates expression string
    def evaluate(self, e):
        total = 0
        lastTerm = 0
        currentNumber = 0
        lastOp = "+"

        for i in range(len(e) + 1):
            c = e[i] if i < len(e) else "#"

            if i < len(e) and c.isdigit():
                currentNumber = currentNumber * 10 + int(c)
            else:
                if lastOp == "+":
                    total += lastTerm
                    lastTerm = currentNumber
                elif lastOp == "-":
                    total += lastTerm
                    lastTerm = -currentNumber
                else:
                    lastTerm *= currentNumber

                if i < len(e):
                    lastOp = c
                currentNumber = 0

        total += lastTerm
        return total

# TC: O(n * 4^n) worst case.
# SC: O(n) recursion depth, plus expressions and output.

# =====================================================
# Optimal:
# Approach: Backtrack with running value and the last signed term.
# Pattern: Handle precedence by replacing the last term with its product.


class Solution:
    """
    Steps:
    - Choose the next operand length, excluding multi-digit leading zeros.
    - Apply addition or subtraction directly and store the signed term.
    - For multiplication, remove the last term and add its product with the
      operand.

    Related: Combination Sum.
    """

    def addOperators(self, s, target):
        # List to store results
        result = []

        # If empty string, return empty list
        if not s:
            return result

        # Start backtracking with an empty expression
        self.backtrack(s, target, 0, 0, 0, "", result)

        return result

    def backtrack(self, num, target, pos, value, last, expr, result):
        n = len(num)

        # If we consumed the string
        if pos == n:
            # If evaluated value matches target
            if value == target:
                result.append(expr)
            return

        currNum = 0

        # Try all splits
        for end in range(pos, n):

            # Leading zero check
            if end > pos and num[pos] == '0':
                break

            # Build current number
            currNum = currNum * 10 + int(num[end])
            part = num[pos:end+1]

            # If first position → no operator allowed
            if pos == 0:
                self.backtrack(
                    num, target, end + 1, currNum, currNum, part, result
                )
            else:
                # '+'
                self.backtrack(num, target, end+1,
                               value + currNum,
                               currNum,
                               expr + "+" + part,
                               result)

                # '-'
                self.backtrack(num, target, end+1,
                               value - currNum,
                               -currNum,
                               expr + "-" + part,
                               result)

                # '*'
                self.backtrack(num, target, end+1,
                               value - last + last * currNum,
                               last * currNum,
                               expr + "*" + part,
                               result)

# TC: O(n * 4^n) worst case.
# SC: O(n) recursion depth, plus expressions and output.
