Generate Parentheses

Given an integer n.
Generate all possible combinations of well-formed parentheses of length 2 x N.

Example 1

    Input : n = 3
    Output : [ "((()))" , "(()())" , "(())()" , "()(())" , "()()()" ]

Example 2

    Input : 2
    Output : [ "(())" , "()()" ]

Constraints

    1 <= n <= 8

----------------------------------------------------------------




class Solution {

private:
    void helper(int open, int close, string s, vector<string>& ans, int n){

        if((open + close) == 2*n && open == close){
            ans.push_back(s);
            return;
        }

        if(open<n)
            helper(open+1, close, s+"(", ans,n);

        if(close<open){
            helper(open, close+1, s+")", ans,n);    
        }

    }

public:
    vector<string> generateParenthesis(int n) {

            vector<string> ans;

            helper(0,0,"", ans,n);

            return ans;
    }
};

TC: O(4^n / sqrt(n))
    - for each node we have 2 choices
SC: O(N)
    - O(N) for recursion stack