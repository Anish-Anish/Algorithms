Pascals Triangle II

Given an integer r, return all the values in the rth row (1-indexed) in Pascals Triangle in correct order.

In Pascal s triangle:

    The first row has one element with a value of 1.
    Each row has one more element in it than its previous row.
    The value of each element is equal to the sum of the elements directly above it when arranged in a triangle format.

Example 1

    Input: r = 4
    Output: [1, 3, 3, 1]

    Explanation:
    The Pascals Triangle is as follows:

        1

        1 1

        1 2 1

        1 3 3 1

        ....

        Thus the 4th row is [1, 3, 3, 1]

Example 2

    Input: r = 5

    Output: [1, 4, 6, 4, 1]

    Explanation:

    The Pascals Triangle is as follows:

        1

        1 1

        1 2 1

        1 3 3 1

        1 4 6 4 1

        ....

        Thus the 5th row is [1, 4, 6, 4, 1]

Constraints

    1 <= r <= 30
    All values will fit inside a 32-bit integer.

=====================================================

Brute:

Type 2 : asking entire row


private:
    int NCR(int n, int r) {
        if (r > n - r) r = n - r;

        if (r == 1) return n;

        int res = 1;

        for (int i = 0; i < r; i++) {
            res = res * (n - i);
            res = res / (i + 1);
        }
        return res;
    }


public:
    vector<int> getRow(int r) {
        vector<int> ans;

        for (int c = 0; c < r; c++) {
            cout<<(NCR(r - 1, c));
        }

        return ans;
    }



Tc: O(r * n)
    - Thus, value at row 4 and column 2 = 3

Sc: O(1) 
    - excluding the space for the output array.
    - no extra space used


=======================================================

Optimal:


          1
        1   1               
      1   2   1
    1   3   3   1
  1   4   6   4   1
1   5  10  10  5   1     <- lets say this row 

5     -> row
 C    
  0   -> column

->  C(5,0) 
    1

->  C(5, 1) 

    5 / 1 = 5

->  C(5, 2) 

    5 × 4
   --------  = 10
    1 × 2   

->  C(5, 3)

    5 × 4 × 3
   -----------  = 10
    1 × 2 × 3   

-> C(5, 4)

    5 × 4 × 3 × 2
    ---------------  = 5
    1 × 2 × 3 × 4   

-> C(5, 5)

    1

-----------------------------

ans * (row  - col)
      ------------
           col 

class Solution {
   public:
    vector<int> pascalTriangleII(int r) {
        vector<int> ans(r);

        ans[0] = 1;

        for (int i = 1; i < r; i++) {
            ans[i] = (ans[i - 1] * (r - i)) / i;
        }

        return ans;
    }
};




steps:
    1. Initialize a vector ans of size r to store the values of the rth row.
    2. Set the first element of ans to 1, as the first element of any row in Pascals Triangle is always 1.
    3. Iterate from 1 to r-1 to calculate each subsequent element in the row using the formula:
       ans[i] = (ans[i - 1] * (r - i)) / i
    4. Return the vector ans containing the values of the rth row.

TC: O(r)
    - We iterate r-1 times to compute the values of the rth row.    
    - Thus, value at row 4 and column 2 = 3
SC: O(1)
    - excluding the space for the output array.
    - no extra space used 
