3794. Reverse String Prefix

You are given a string s and an integer k.
Reverse the first k characters of s and return the resulting string.

 

Example 1:

    Input: s = "abcd", k = 2

    Output: "bacd"

    Explanation:​​​​​​​

    The first k = 2 characters "ab" are reversed to "ba". The final resulting string is "bacd".

Example 2:

    Input: s = "xyz", k = 3

    Output: "zyx"

    Explanation:

    The first k = 3 characters "xyz" are reversed to "zyx". The final resulting string is "zyx".

Example 3:

    Input: s = "hey", k = 1

    Output: "hey"

    Explanation:

    The first k = 1 character "h" remains unchanged on reversal. The final resulting string is "hey".

 

Constraints:

1 <= s.length <= 100
s consists of lowercase English letters.
1 <= k <= s.length


====================================================

class Solution {
public:
    string reversePrefix(string s, int k) {
        int n = s.size();

        for(int i =0;i<=((k-1)/2);i++){
            swap(s[i],s[k-1-i]);
        }
        return s;
    }
};

====================================================

class Solution {

private:
    void reverse(string& s, int start, int end){
        while (start < end) {
            char temp = s[start];
            s[start] = s[end];
            s[end] = temp;

            start++;
            end--;
        }
    }
public:
    string reversePrefix(string s, int k) {
        reverse(s, 0, k - 1);
        return s;
    }
};