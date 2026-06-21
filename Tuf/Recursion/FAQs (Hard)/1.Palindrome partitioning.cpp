Palindrome partitioning


Given a string s partition string s such that every substring of partition is palindrome.
Return all possible palindrome partition of string s.


Example 1

Input : s = "aabaa"
Output : [ 
            [ "a", "a", "b", "a", "a"] , 
            [ "a", "a", "b", "aa"] , 
            [ "a", "aba", "a"] , 
            [ "aa", "b", "a", "a"] , 
            [ "aa", "b", "aa" ] , 
            [ "aabaa" ] 
        ]

Explanation : Above all are the possible ways in which the string can be
partitioned so that each substring is a palindrome.

Example 2

    Input : s = "baa"
    Output : [ [ "b", "a", "a"] , [ "b", "aa" ] ]

Explanation : Above all are the possible ways in which the string can be
partitioned so that each substring is a palindrome.



Constraints

1<= s.length <= 16
s contains only lowercase English letters.


--------------------------------------------------------------------------------------------------


class Solution {
   private:
    bool isPalindrome(string s, int start, int end) {
        while (start <= end) {
            if (s[start++] != s[end--]) return false;
        }
        return true;
    }

    void helper(int index, vector<string>& temp, vector<vector<string>>& ans,
                string s, int n) {
        if (index == n) {
            ans.push_back(temp);
            return;
        }

        for (int i = index; i < n; i++) {
            if (isPalindrome(s, index, i)) {
                temp.push_back(s.substr(index, i - index + 1));
                helper(i + 1, temp, ans, s, n);
                temp.pop_back();
            }
        }
    }

   public:
    vector<vector<string>> partition(string s) {
        int n = s.size();

        vector<vector<string>> ans;
        vector<string> temp;
        helper(0, temp, ans, s, n);

        return ans;
    }
};