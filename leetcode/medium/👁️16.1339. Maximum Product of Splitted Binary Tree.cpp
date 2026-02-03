1339. Maximum Product of Splitted Binary Tree

Given the root of a binary tree, split the binary tree into two subtrees by removing one edge such that the product of the sums of the subtrees is maximized.

Return the maximum product of the sums of the two subtrees. Since the answer may be too large, return it modulo 109 + 7.

Note that you need to maximize the answer before taking the mod and not after taking it.

 

Example 1:
                 --------
                 |  1   |
                 --------
                /        \                        -------              -------
          --------      --------    ->            |  1   |             |  2  |
          |  2   |      |  3   |                  -------              ------- 
          --------      --------                  /      \                  \
         /        \         /                  -------  -------           -------
    --------   --------   --------             |  2  |  |  3  |           |  3  |
    |  4   |   |  5   |   |  6   |             -------  -------           -------
    --------   --------   --------                                           /       
                                                                        -------
                                                                        |  6  |
                                                                        -------
Input: root = [1,2,3,4,5,6]
Output: 110
Explanation: Remove the red edge and get 2 binary trees with sum 11 and 10. Their product is 110 (11*10)


Exapmple 2:
                    --------
                    |  1   |
                    --------
                            \                                -------
                            --------                         |  1  |                            
                            |  2   |                         -------                        --------
                            --------                               \                        |  4   |
                           /        \              ➡️           --------                    --------
                    --------      --------                      |  2   |                   /        \
                    |  3   |      |  4   |                      --------              -------     --------
                    --------      --------                      /                     |  5  |     |  6   |
                                 /        \                    -------                -------     --------
                             --------   --------               |  3  |     
                             |  5   |   |  6   |               -------     
                             --------   --------

Input: root = [1,null,2,3,4,null,null,5,6]
Output: 90
Explanation: Remove the red edge and get 2 binary trees with sum 15 and 6.Their product is 90 (15*6)


Constraints:
    The number of nodes in the tree is in the range [2, 5 * 104].
    1 <= Node.val <= 10^4


======================================================


/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    long long MOD = 1e9 + 7;
    long long ans = 0;

    long long dfs(TreeNode* node) {
        if (!node) return 0;

        node->val += dfs(node->left) + dfs(node->right);
        return node->val;
    }

    int maxProduct(TreeNode* root) {
        long long total = dfs(root);

        queue<TreeNode*> q;
        q.push(root);

        while (!q.empty()) {
            TreeNode* node = q.front();
            q.pop();

            if (!node) continue;

            long long cur = (total - node->val) * node->val;
            ans = max(ans, cur);

            if (node->left) q.push(node->left);
            if (node->right) q.push(node->right);
        }

        return ans % MOD;
    }
};

steps:
1. Define a DFS function to calculate the sum of all nodes in the binary tree and update each nodes value to be the sum of its subtree.
2. Use a queue to perform a level-order traversal of the tree.
3. For each node, calculate the product of the sum of the subtree rooted at that node and the sum of the rest of the tree.
4. Keep track of the maximum product found during the traversal.
5. Return the maximum product modulo 10^9 + 7.

TC:
    - O(N), where N is the number of nodes in the binary tree.

Sc:
    - O(H), where H is the height of the binary tree, due to the recursion stack in DFS.
    


=======================================================


class Solution {
public:
long long mod = 1e9 + 7;
long long total = 0;
long long ans = 0;

    long long subTreeSum(TreeNode* root) {
        if(root == NULL)    return 0;

        long long leftSum = subTreeSum(root->left);
        long long rightSum = subTreeSum(root->right);

        ans = max(ans, (leftSum * (total - leftSum)));
        ans = max(ans, (rightSum * (total - rightSum)));

        return leftSum + rightSum + root->val;
    }

    void totalSum(TreeNode* root) {
        if(root == NULL)    return;
        total += root->val;
        totalSum(root->left);
        totalSum(root->right);
    }

    int maxProduct(TreeNode* root) {
        totalSum(root);
        subTreeSum(root);
        return ans % mod;
    }
};



steps:
1. Define a function `totalSum` to calculate the total sum of all nodes in the binary tree.
2. Define a function `subTreeSum` to calculate the sum of each subtree and update the maximum product found.
3. In `maxProduct`, first calculate the total sum, then compute the maximum product using the subtree sums.
4. Return the maximum product modulo 10^9 + 7.

TC:
    - O(N), where N is the number of nodes in the binary tree.
Sc:
    - O(H), where H is the height of the binary tree, due to the recursion stack in DFS.