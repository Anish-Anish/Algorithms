First and last occurrence

Given an array of integers nums sorted in non-decreasing order, 
find the starting and ending position of a given target value. 
If the target is not found in the array, return [-1, -1].


Example 1

    Input: nums = [5, 7, 7, 8, 8, 10], target = 8
    Output: [3, 4]

    Explanation:The target is 8, and it appears in the array at indices 3 and 4, 
    so the output is [3,4]

Example 2

    Input: nums = [5, 7, 7, 8, 8, 10], target = 6
    Output: [-1, -1]

    Expalantion: The target is 6, which is not present in the array. 
    Therefore, the output is [-1, -1].

Example 3

    Input: nums = [5, 7, 7, 8, 8, 10], target = 5

    Output: [0, 0]


Constraints

  0 <= nums.length <= 10^5
  -10^9 <= nums[i] <= 10^9
  nums is a non-decreasing array.
  -10^9 <= target <= 10^9


---------------------------------------------------------------

Btute force:

Approach: linear search

vector<int> searchRange(vector<int>& nums, int target)
    {
        int first = -1, last = -1;
        vector<int> ans;

        for (int i = 0; i < nums.size(); i++) {
            if (nums[i] == target) {
                if (first == -1)   first = i; 
                last = i; 
            }
        }

        ans.push_back(first);
        ans.push_back(last);
        return ans;
    }

TC: O(N)
SC: O(1)

---------------------------------------------------------------

Better:

Approach: Using Bounds

Take Away:
- no mid == x search required
- lower bound and upper bound 

int lowerBound(vector<int> &nums, int target) {
        int low = 0, high = nums.size() - 1;
        int ans = nums.size(); 

        while(low <= high) {
            int mid = (low + high) / 2;

            if(nums[mid] >= target) {
                ans = mid;  
                high = mid - 1;  
            }

            else {
                low = mid + 1; 
            }
        }
        return ans;
    }

int upperBound(vector<int> &nums, int target) {
    int low = 0, high = nums.size() - 1;
    int ans = nums.size();  

    while(low <= high) {
        int mid = (low + high) / 2;

        if(nums[mid] > target) {
            ans = mid;  
            high = mid - 1;  
        } 
        else {
            low = mid + 1;
        }
    }
    return ans;
}

public:
    vector<int> searchRange(vector<int> &nums, int target) {

        int firstOcc = lowerBound(nums, target);  

        if(firstOcc == nums.size() || nums[firstOcc] != target) return {-1, -1};  // This is imp

        int lastOcc = upperBound(nums, target) - 1;  
        
        return {firstOcc, lastOcc};  
    }


TC: O(logN)  O(logN) = 2 * O(logN)
SC: O(1)

----------------------------------------------------------------

Optimal:

Approach: Binary Search

class Solution
{
private:

    int firstOccurrence(vector<int> &nums, int target) {
        int low = 0, high = nums.size() - 1;
        int first = -1;

        while(low <= high) {
            int mid = low + high / 2; 

            if(nums[mid] == target) {
                first = mid;
                high = mid - 1;   // this is the change b/w first and last occurence
            } 

            else if(nums[mid] < target) {
                low = mid + 1;  
            } 
            
            else {
                high = mid - 1;  
            }
        }
        return first;
    }

    int lastOccurrence(vector<int> &nums, int target) {
        int low = 0, high = nums.size() - 1;
        int last = -1;

        while(low <= high) {
            int mid = low + high / 2;

            if(nums[mid] == target) {
                last = mid;
                low = mid + 1;  // this is the change b/w first and last occurence
            } 
            
            else if(nums[mid] < target) {
                low = mid + 1;  
            } 
            
            else {
                high = mid - 1; 
            }
        }
        return last;
    }

public:
    vector<int> searchRange(vector<int> &nums, int target) {

        int first = firstOccurrence(nums, target); 
        
        if(first == -1) return {-1, -1};  

        int last = lastOccurrence(nums, target);  

        return {first, last};  
    }
};




