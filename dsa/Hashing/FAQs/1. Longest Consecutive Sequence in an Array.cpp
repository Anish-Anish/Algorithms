Longest Consecutive Sequence in an Array

Given an array nums of n integers.

Return the length of the longest sequence of consecutive integers. 
The integers in this sequence can appear in any order.


Example 1

    Input: nums = [100, 4, 200, 1, 3, 2]

    Output: 4

    Explanation: The longest sequence of consecutive elements in the array is [1, 2, 3, 4], 
    which has a length of 4. This sequence can be formed regardless of the 
    initial order of the elements in the array.

Example 2

    Input: nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]

    Output: 9

    Explanation: The longest sequence of consecutive elements in the array is [0, 1, 2, 3, 4, 5, 6, 7, 8], 
    which has a length of 9. 


======================================================

Brute:


Approach: 2 for loops

int longestConsecutive(vector<int>& a) {
        int n = a.size();
       
        if (n == 0) return 0; 
    
        int longest = 1; 
        unordered_set<int> st;
    
        for (int i = 0; i < n; i++) {
            st.insert(a[i]);
        }
     
        for (auto it : st) {
            if (st.find(it - 1) == st.end()) {
                int cnt = 1; 
                int cnt = 1; 
                int x = it; 
    
             while (st.find(x + 1) != st.end()) {
                    x = x + 1; 
                    cnt = cnt + 1; 
                }
                longest = max(longest, cnt);
            }
        }
        return longest;
    }




TC: O(N)
    - O(N) for inserting into set
    - O(N) for traversing the set
SC: O(N)



======================================================


Better:

Approach: Sorting + Linear search


class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        
        sort(nums.begin(),nums.end());

        int ans =1;

        int n = nums.size();
        if( n == 0 ) return 0;
        int count =0;
        int last_smaller = INT_MIN;
        for(int i=0;i<n;i++){
            
            if(nums[i]-1== last_smaller){
                count+=1;
                last_smaller = nums[i];
            }
            else if(nums[i]!=last_smaller){
                count = 1;
                last_smaller= nums[i];
            }

            ans = max(ans, count);
        }

        return ans;
    }
};



TC : O(N log N) + O(N)
    - O(N log N) for sorting
    - O(N) for traversing the array

SC : O(1)


======================================================

Optimal:

Approach: Hashing + Linear search


class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        
        int n = nums.size();

        unordered_set<int> st;

        for(int i=0;i<n;i++){
            st.insert(nums[i]);
        }

        int longest =1;
        int count =0;

        for(int n : st){
            if(st.find(n-1) == st.end()){

                count =1;
                int num = n;
                while(st.find(num+1) != st.end()){
                    count++;
                    num ++;
                }
            }

            longest = max(longest, count);
            
        }

        return longest;

        
    }
};


TC: O(N)
    - O(N) for inserting into set
    - O(N) for traversing the set
    
SC: O(N)
