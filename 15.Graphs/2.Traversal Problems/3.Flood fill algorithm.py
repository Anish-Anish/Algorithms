"""
Flood fill algorithm

An image is represented by a 2-D array of integers, each integer representing
the pixel value of the image. Given a coordinate (sr, sc) representing the
starting pixel (row and column) of the flood fill, and a pixel value newColor,
"flood fill" the image.

To perform a flood fill, consider the starting pixel, plus any pixels connected
4-directionally to the starting pixel of the same colour as the starting pixel,
plus any pixels connected 4-directionally to those pixels (also with the same
colour as the starting pixel), and so on. Replace the colour of all of the
aforementioned pixels with the newColor.

Example 1:
    Input: image = [ [1, 1, 1], [1, 1, 0], [1, 0, 1] ], sr = 1, sc = 1, newColor
        = 2
    Diagram:
        +---+---+---+
        | 1 | 1 | 1 |
        +---+---+---+
        | 1 | 1 | 0 |
        +---+---+---+
        | 1 | 0 | 1 |
        +---+---+---+
    Output: [ [2, 2, 2], [2, 2, 0], [2, 0, 1] ]
    Explanation: From the center of the image with position (sr, sc) = (1, 1)
        (i.e., the red pixel), all pixels connected by a path of the same color
        as the starting pixel (i.e., the blue pixels) are colored with the new
        color.
        Note the bottom corner is not colored 2, because it is not
        4-directionally connected to the starting pixel.

Example 2:
    Input: image = [ [0, 1, 0], [1, 1, 0], [0, 0, 1] ], sr = 2, sc = 2, newColor
        = 3
    Output: [ [0, 1, 0], [1, 1, 0], [0, 0, 3] ]
    Explanation: Starting from the pixel at position (2, 2) (i.e., the blue
        pixel), we flood fill all adjacent pixels that have the same color as
        the starting pixel. In this case, only the pixel at position (2, 2)
        itself is of the same color. So, only that pixel gets colored with the
        new color, resulting in the updated image.

Constraints:
    · n == image.length
    · m == image[i].length
    · 1 <= m, n <= 50
    · 0 <= image[i][j], color < 2^16
    · 0 <= sr < n
    · 0 <= sc < m

Worked example:
    1. Start at (0, 0) in [[1, 1], [1, 0]] and fill with color 2.
    2. The three connected ones become 2, while the zero is unchanged.

Source:
https://takeuforward.org/practice/dsa/flood-fill-algorithm
"""

newColor = 2

# =====================================================
# Solution:
# Approach: Traverse only pixels matching the starting color.
# Pattern: A fill is the connected component of the initial pixel color.


class Solution:
    """
    Steps:
    - Initialise a new image to store the image after flood fill. (The given
      image can be used for the same but it is considered a good practice if the
      given input is not altered.).
    - Starting from the given pixel, a recursive DFS traversal is performed
      during which all the pixels having same initial color are marked with new
      color in the new image.
    - Once the traversal terminates, the new image stores the flood filled
      image.

    Related: Number of islands.
    """

    def __init__(self):
        # delRow and delCol for neighbors
        self.delRow = [-1, 0, 1, 0]
        self.delCol = [0, 1, 0, -1]

    def isValid(self, i, j, n, m):
        # Return false if pixel is invalid
        if i < 0 or i >= n:
            return False
        if j < 0 or j >= m:
            return False
        # Return true if pixel is valid
        return True

    def dfs(self, row, col, ans, image, newColor, iniColor):
        # color with new color
        ans[row][col] = newColor

        # Getting the dimensions of image
        n = len(image)
        m = len(image[0])

        # Traverse the 4 neighbors
        for i in range(4):
            # Coordinates of new pixel
            nrow = row + self.delRow[i]
            ncol = col + self.delCol[i]

            # check for valid, unvisited pixels
            # having same initial color
            if (
                self.isValid(nrow, ncol, n, m) and
                image[nrow][ncol] == iniColor and
                ans[nrow][ncol] != newColor
            ):
                # Recursively perform DFS
                self.dfs(nrow, ncol, ans, image, newColor, iniColor)

    def floodFill(self, image, sr, sc, newColor):
        # Store initial color
        iniColor = image[sr][sc]

        # To store the updated image
        ans = [row[:] for row in image]

        # Start DFS traversal from start cell
        self.dfs(sr, sc, ans, image, newColor, iniColor)

        # Return the answer image
        return ans

# TC: O(N*M).
# SC: O(N*M).
