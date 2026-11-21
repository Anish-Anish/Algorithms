Pow(x,n)


Implement the power function pow(x, n) , which calculates the x raised to n i.e. xn.


Note : In output print 4 digits places after decimal point.


Example 1

    Input : x = 2.0000 , n = 10
    Output : 1024.0000

    Explanation : Answer = 2^10 => 1024.

Example 2

    Input : x = 2.0000 , n = -2
    Output : 0.2500

    Explanation : Answer = 2^(-2) = 1/4 => 0.25.



Constraints

    -100.0 <= x <= 100.0
    -231 <= n <= 231 - 1
    -104 <= xn <= 104
    Either x is not zero or n>0.
    n is an integer.

=======================================================

Brute:

Approach: Brute Force Approach

class Solution {
public:
    double myPow(double x, int n) {

        if (n == 0 || x == 1.0) return 1; 
        
        long long temp = n; 
        
        if (n < 0) { 
            x = 1 / x;
            temp = -1*1LL*n;
        }

        double ans = 1;

        for (long long i = 0; i < temp; i++) {
            ans *= x; 
        }
        return ans;
    }
};

TC: O(N)
SC: O(1)

----------------------------------------------------------------

better:

Approach: Iterative Approach

class Solution {
public:
    double myPow(double x, int n) {
        long long num = n;  // important

        if (num < 0) {
            x = 1 / x;
            num = -1 * num;
        }

        double result = 1;

        while (num > 0) {
            if (num % 2 == 1) {
                result *= x;
            }
            x *= x;
            num /= 2;
        }

        return result;
    }
};



----------------------------------------------------------------



Optimal:

Approach: Recursion

class Solution {
public:
    double myPow(double x, int n) {
        
        if(n<0){
            x = 1/x;
            n = -1 * n;
        }

        long long num = n;

        if(n == 0 ) return 1;

        if(n%2 ==1){
            return x * myPow(x, n-1);
        }
        return myPow(x*x,n/2);
    }
};

