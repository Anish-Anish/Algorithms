Pascal s Triangle I


Given two integers r and c, return the value at the rth row and cth column (1-indexed) in a Pascal s Triangle.


In Pascal s triangle:

    The first row contains a single element 1.
    Each row has one more element than the previous row.
    Every row starts and ends with 1.

    For all interior elements (i.e., not at the ends), the value at position (r, c) is computed as the sum of the two elements directly above it from the previous row:
    Pascal[r][c]=Pascal[r−1][c−1]+Pascal[r−1][c] where indexing is 1-based

Example 1

    Input: r = 4, c = 2
    Output: 3

    Explanation: The Pascal s Triangle is as follows:

        1

        1 1

        1 2 1

        1 3 3 1

        ....

    Thus, value at row 4 and column 2 = 3

Example 2

    Input: r = 5, c = 3
    Output: 6

    Explanation: The Pascal s Triangle is as follows:

        1

        1 1

        1 2 1

        1 3 3 1

        1 4 6 4 1

        ....

    Thus, value at row 5 and column 3 = 6

Constraints

    1 <= r, c <= 30
    c <= r
    All values will fit inside a 32-bit integer.


======================================================


Brute:

Type 1: if they give the row and column, asking element at that position.

class Solution {
   private:
    int NCR(int n, int r) {
        if (r > n - r) r = n - r;

        if (r == 1) return n;

        int res = 1;

        for (int i = 0; i < r; i++) {   #based on the trick in Observations.
            res = res * (n - i);        # numerator and multiply with previous numerators value
            res = res / (i + 1);
        }
        
        return res;
    }

   public:
    int pascalTriangleI(int r, int c) { return NCR(r - 1, c - 1); }
};

Observations:

-  one trick:
    N
      C
       R
    eg:       7!         7*6*5*4*3*2*1
       7C2 = ----    = ----------------
             2!* 5!    (2*1)(5*4*3*2*1)
            
               (7*6) 
            =  -----
               (2*1)
            

        - in this example you can observe that 5*4*3*2*1 got cancelled. 
        - then only 7*6 and 2 *1 is remaining
        - from this we can conclude based on the 'r' value the factorial will cancel
        - we can say that r times the factorial will cancel

- then we can iterate till r value only.

Tc: O(r) 
    - for calculating nCr
Sc: O(1)
    - no extra space used


