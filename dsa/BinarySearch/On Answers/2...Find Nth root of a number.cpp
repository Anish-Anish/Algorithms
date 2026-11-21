Find Nth root of a number


Given two numbers N and M, find the Nth root of M. 
The Nth root of a number M is defined as a number X such that when X is 
raised to the power of N, it equals M. 
If the Nth root is not an integer, return -1.


Example 1

    Input: N = 3, M = 27
    Output: 3

    Explanation: The cube root of 27 is equal to 3.

Example 2

    Input: N = 4, M = 69
    Output:-1

    Explanation: The 4th root of 69 does not exist. So, the answer is -1.

Constraints

  1 <= N <= 30
  1 <= M <= 10^9

----------------------------------------------------------------

Brute:

Approach: linear Iteration


class Solution {
private:

    long long func(int b, int exp) {
        long long ans = 1;
        long long base = b;
        
        while (exp > 0) {
            if (exp % 2) {
                exp--;
                ans = ans * base;
            } else {
                exp /= 2;
                base = base * base;
            }
        }
        return ans;
    }
public:
    
    int NthRoot(int N, int M) {
        
        for (int i = 1; i <= M; i++) {
            long long val = func(i, N);
            
            if (val == M * 1ll) {
                return i; 
            } else if (val > M * 1ll) {
                break;
            }
        }
        return -1; 
    }
};


TC: O(M * logN)

    - M is the range of the answer
    - logN is for the power function
SC: O(1)

------------------------------------------------------------------------

Optimal:

Approach: Binary Search 


class Solution {
private:
    /* Helper function to check the power of mid 
    with respect to m Returns: 1 - if mid^n == m,
    0 - if mid^n < m and 2 - if mid^n > m */
    int func(int mid, int n, int ele) {
        long long ans = 1;
        for (int i = 1; i <= n; i++) {
            ans *= mid;
            if (ans > ele) return 2;
        }
        if (ans == ele) return 1;
        return 0;
    }
public:
    
    int NthRoot(int N, int ele) {
        
        int low = 1, high = ele;
        
        while (low <= high) {
            int mid = (low + high) / 2;
            int midN = func(mid, N, ele);
            if (midN == 1) {
                
                return mid;
            } 
            else if (midN == 0) {
                low = mid + 1;
            } 
            else {
                high = mid - 1;
            }
        }
        return -1;
    }
};


TC: O(logM * N)

    - logM is for the binary search
    - N is for the power function


SC: O(1)

