Word Search

Given a grid of n x m dimension grid of characters board and a string word.
The word can be created by assembling the letters of successively surrounding cells,
whether they are next to each other vertically or horizontally.
It is forbidden to use the same letter cell more than once.

Return true if the word exists in the grid otherwise false.


Example 1

    Input : board = [ 
        ["A", "B", "C", "E"] , 
        ["S" ,"F" ,"C" ,"S"] , 
        ["A", "D", "E", "E"] 
    ] , word = "ABCCED"

    Output : true

    Explanation : The word is coloured in yellow.

Example 2

    Input : board = [
        ["A", "B", "C", "E"] , 
        ["S", "F", "C", "S"] , 
        ["A", "D", "E", "E"]
    ] , word = "SEE"

    Output : true

    Explanation : The word is coloured in yellow.



Constraints

    n = board.length
    m = board[i].length
    1 <= n, m <=6
    1 <= word.length <= 15
    board and word consist of only lowercase and uppercase English letters.



---------------------------------------------------------------------------------------------------------


class Solution {
public:
    bool func(vector<vector<char> > & v, int i, int j, string& s, int k) {
        if (k == s.length()) {
            return true;
        }
        if (i < 0 || j < 0 || i >= v.size() || j >= v[0].size() || s[k] != v[i][j]) {
            return false;
        }

        bool ans = false;

        char x = v[i][j];
        v[i][j] = ' ';

        ans |= func(v, i + 1, j, s, k + 1);
        ans |= func(v, i - 1, j, s, k + 1);
        ans |= func(v, i, j + 1, s, k + 1);
        ans |= func(v, i, j - 1, s, k + 1);

        v[i][j] = x;
        
        return ans;
    }
    bool exist(vector<vector<char> >& board, string word) {
        for (int i = 0; i < board.size(); i++) {
            for (int j = 0; j < board[0].size(); j++) {
                if (board[i][j] == word[0]) {
                    if (func(board, i, j, word, 0)) {
                        return true;
                    }
                }
            }
        }
        return false;
    }
};