"""
Lemonade Change

Each lemonade at a booth sells for $5. Consumers are lining up to place
individual orders, following the billing order. Every consumer will purchase a
single lemonade and may pay with a $5, $10, or $20 bill. Each customer must
receive the appropriate change so that the net transaction is $5. Initially,
there is no change available.

Determine if it is possible to provide the correct change to every customer.
Return true if the correct change can be given to every customer, and false
otherwise.

Given an integer array bills, where bills[i] is the bill the ith customer pays,
return true if the correct change can be given to every customer, and false
otherwise.

Example 1:
    Input: bills = [5, 5, 10, 5, 20]
    Output: true
    Explanation: Initially we have $0 available for change.
        From first two customers, we will collect two $5 bills in order. After
        the first two customers we have two $5 bills available with us for
        change.
        From the third customer , we collect bill of $10 and give back $5. After
        third customer we have one $5 and one $10 bill available with us for
        change.
        From fourth customer , we collect $5 bill. After fourth customer we have
        two $5 and one $10 bills available with us for change if required.
        From fifth customer , we collect bill of $20 and give back $15 (one $10
        + one $5 bill).
        Since all the customers did receive the change correctly , so we return
        true.

Example 2:
    Input: bills = [5, 5, 10, 10, 20]
    Output: false
    Explanation: From first two customers, we will collect two $5 bills in
        order. After the first two customers we have two $5 bills available with
        us for change.
        From third customer , we collect $10 and give back $5. After the third
        customer we have one $5 and one $10 bill available with us for change.
        From fourth customer , we collect $10 and give back $5. After the fourth
        customer we have two $10 bill available with us for change.
        From fifth customer , we collect $20 , we cannot give the $15 change as
        we have two $10 bills.
        Since all the customers did not receive the change correctly , the we
        return false.

Constraints:
    1 <= bills.length <= 10^5
    bills[i] = {5 , 10 , 20}

Worked example:
    1. For bills = [5, 5, 5, 10, 20, 10], collect three fives before the first
       ten.
    2. Give one five for the ten. Then use the ten and one five for the twenty.
    3. One five remains for the last customer, so every customer gets change.

Source:
https://takeuforward.org/practice/dsa/lemonade-change
"""

# =====================================================
# Solution:
# Approach: Track fives and tens, preferring one of each for a twenty.
# Pattern: Use a ten when possible to keep fives for customers paying with tens.


class Solution:
    """
    Steps:
    - Collect each five and give one five in change for a ten.
    - For a twenty, give a ten and a five if available, or try three fives.

    Related: Assign Cookies.
    """

    # Function to find whether each customer can
    # be provided with correct change
    def lemonadeChange(self, bills):

        # Counter for $5
        five = 0

        # Counter for $10
        ten = 0

        # Iterate through each customer's bill
        for bill in bills:

            # If the customer's bill is $5
            if bill == 5:
                # Increment $5
                five += 1

            # If the customer's bill is $10
            elif bill == 10:
                # Check if there are $5 bills available to give change
                if five > 0:
                    # Use one $5
                    five -= 1
                    # Receive one $10
                    ten += 1
                else:
                    # If no $5 bill available, return false
                    return False

            # If the customer's bill is $20
            else:
                # Check if there are both $5 and $10 bills available to give
                # change
                if five > 0 and ten > 0:
                    # Use one $5
                    five -= 1
                    # Use one $10
                    ten -= 1
                # If there are not enough $10 bills,
                # check if there are at least three $5 bills available
                elif five >= 3:
                    # Use three $5 bills
                    five -= 3
                else:
                    # If unable to give change, return false
                    return False

        # Return true
        return True

# TC: O(N).
# SC: O(1).
