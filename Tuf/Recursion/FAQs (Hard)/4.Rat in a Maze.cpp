Rat in a Maze

Given a grid of dimensions n x n. A rat is placed at coordinates (0, 0) and
wants to reach at coordinates (n-1, n-1).

Find all possible paths that rat can take to travel from (0, 0) to (n-1, n-1).
The directions in which rat can move are 'U' (up) , 'D' (down) , 'L' (left) , 'R' (right).


The value 0 in grid denotes that the cell is blocked and rat cannot use that cell
for travelling, whereas value 1 represents that rat can travel through the cell.
If the cell (0, 0) has 0 value, then mouse cannot move to any other cell.



Note :

In a path no cell can be visited more than once.
If there is no possible path then return empty vector.

Example 1

    Input : n = 4 , grid = [ [1, 0, 0, 0] , [1, 1, 0, 1], [1, 1, 0, 0], [0, 1, 1, 1] ]
    Output : [ "DDRDRR" , "DRDDRR" ]

    Explanation : The rat has two different path to reach (3, 3).
    The first path is (0, 0) => (1, 0) => (2, 0) => (2, 1) => (3, 1) => (3, 2) => (3, 3).
    The second path is (0,0) => (1,0) => (1,1) => (2,1) => (3,1) => (3,2) => (3,3).

Example 2

    Input : n = 2 , grid = [ [1, 0] , [1, 0] ]
    Output : -1
    Explanation : There is no path that rat can choose to travel from (0,0) to (1,1).



Constraints

    2 <= n <= 5
    0 <= grid[i][j] <= 1

--------------------------------------------------------------------------------------------------------------



vector<vector<int>> visited(5, vector<int>(5, 0));

vector<string> result;

class Solution {
public:
    void path(vector<vector<int>>& m, int x, int y, string dir, int n) {
       
        if (x == n - 1 && y == n - 1) {
            result.push_back(dir);
            return;
        }

        if (m[x][y] == 0) return;

        m[x][y] = 0;

        if (x > 0) path(m, x - 1, y, dir + 'U', n);

        if (y > 0) path(m, x, y - 1, dir + 'L', n);

        if (x < n - 1) path(m, x + 1, y, dir + 'D', n);

        if (y < n - 1) path(m, x, y + 1, dir + 'R', n);

        m[x][y] = 1;
    }

    vector<string> findPath(vector<vector<int>>& grid) {
        int n = grid.size();
       
        result.clear();

        if (grid[0][0] == 0 || grid[n - 1][n - 1] == 0) return result;

        path(grid, 0, 0, "", n);

        sort(result.begin(), result.end());

        return result;
    }
};