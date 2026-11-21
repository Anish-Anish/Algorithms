Split array - largest sum 

        or 

painters partition problem


Given an integer array a of size n and an integer k. Split 
the array a into k non-empty subarrays such that the largest 
sum of any subarray is minimized. Return the minimized largest sum of the split.


Example 1

    Input: a = [1, 2, 3, 4, 5], k = 3
    Output:6

    Explanation: There are many ways to split the array a[] 
    into k consecutive subarrays. The best way to do this is to split the 
    array a[] into [1, 2, 3], [4], and [5], where the largest sum among the three subarrays is only 6.

Example 2

    Input: a = [3,5,1], k = 3
    Output: 5

    Explanation: There is only one way to split the array a[] into 3 subarrays,
    i.e., [3], [5], and [1]. The largest sum among these subarrays is 5.

--------------------------------------------------------------------------------------------------



Optimal: 

Approach : Binary search 



class Solution {
private:
  
    int countPartitions(vector<int> &a, int maxSum) {
        int n = a.size();
        int partitions = 1;
        long long subarraySum = 0;

        for (int i = 0; i < n; i++) {
            if (subarraySum + a[i] <= maxSum) {
                subarraySum += a[i];
            } else {
                partitions++;
                subarraySum = a[i];
            }
        }

        return partitions;
    }

public:
    int largestSubarraySumMinimized(vector<int> &a, int k) {
        
        int low = *max_element(a.begin(), a.end()); 
        int high = accumulate(a.begin(), a.end(), 0);
        while (low <= high) {
            int mid = (low + high) / 2;
            int partitions = countPartitions(a, mid);

            if (partitions > k) {
                low = mid + 1;
            } 
            else {
                high = mid - 1;
            }
        }

        return low;
    }
};


TC: O(N * log(Sum))
    - N = size of array
    - Sum = sum of all elements in the array
SC: O(1)