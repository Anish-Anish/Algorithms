Median of 2 sorted arrays

Given two sorted arrays arr1 and arr2 of size m and n respectively,
return the median of the two sorted arrays.

The median is defined as the middle value of a sorted list of numbers.
In case the length of the list is even, the median is the average of the two middle elements.


Example 1

    Input: arr1 = [2, 4, 6], arr2 = [1, 3, 5]
    Output: 3.5

    Explanation: The array after merging arr1 and arr2 will be [ 1, 2, 3, 4, 5, 6 ].
    As the length of the merged list is even, the median is the average of the two middle elements.
    Here two medians are 3 and 4. So the median will be the average of 3 and 4, which is 3.5.

Example 2

    Input: arr1 = [2, 4, 6], arr2 = [1, 3]
    Output: 3.0

    Explanation: The array after merging arr1 and arr2 will be [ 1, 2, 3, 4, 6 ].
    The median is simply 3.


Constraints

    0 <= m <= 1000
    0 <= n <= 1000
    1 <= m + n <= 2000
    -10^6 <= arr1[i], arr2[i] <= 10^6

------------------------------------------------------------------------------------------------

Brute:

Approach: Merge using 3rd array and find median 

class Solution {
public:
    double median(vector<int>& arr1, vector<int>& arr2) {

        int n1 = arr1.size(), n2 = arr2.size();

        vector<int> merged;

        int i = 0, j = 0;
        while (i < n1 && j < n2) {
            if (arr1[i] < arr2[j]) merged.push_back(arr1[i++]);
            else merged.push_back(arr2[j++]);
        }

        while (i < n1) merged.push_back(arr1[i++]);
        while (j < n2) merged.push_back(arr2[j++]);

        int n = n1 + n2;
        if (n % 2 == 1) {
            return (double)merged[n / 2];  // if arr is odd return middle
        }

        double median = ((double)merged[n / 2] + (double)merged[(n / 2) - 1]) / 2.0;
        return median;
    }
};


TC: O(N + M)

SC: O(N + M)

------------------------------------------------------------------------------------------------

Better:

Approach: Imagination merge using pointers + find meadian

class Solution {
public:

    double median(vector<int>& arr1, vector<int>& arr2) {

        int n1 = arr1.size(), n2 = arr2.size();
        int n = n1 + n2; 

        int ind2 = n / 2;
        int ind1 = ind2 - 1;
        int cnt = 0;
        int ind1el = -1, ind2el = -1;

        int i = 0, j = 0;
        while (i < n1 && j < n2) {
            if (arr1[i] < arr2[j]) {
                if (cnt == ind1) ind1el = arr1[i];
                if (cnt == ind2) ind2el = arr1[i];
                cnt++;
                i++;
            } else {
                if (cnt == ind1) ind1el = arr2[j];
                if (cnt == ind2) ind2el = arr2[j];
                cnt++;
                j++;
            }
        }

        while (i < n1) {
            if (cnt == ind1) ind1el = arr1[i];
            if (cnt == ind2) ind2el = arr1[i];
            cnt++;
            i++;
        }
        while (j < n2) {
            if (cnt == ind1) ind1el = arr2[j];
            if (cnt == ind2) ind2el = arr2[j];
            cnt++;
            j++;
        }

        if (n % 2 == 1) {
            return (double) ind2el;
        }

        return (double) ((double) (ind1el + ind2el)) / 2.0;
    }
};

TC: O(N + M)
SC: O(1)


------------------------------------------------------------------------------------------------

Optimal:

Approach: Binary Search


class Solution {
public:
    double median(vector<int>& arr1, vector<int>& arr2) {
        int n1 = arr1.size(), n2 = arr2.size();

        if (n1 > n2) return median(arr2, arr1);         // Important

        int n = n1 + n2;
        
        int left = (n1 + n2 + 1) / 2; 

        int low = 0, high = n1;
        while (low <= high) {
            
            int mid1 = (low + high) >> 1; 
            
            int mid2 = left - mid1; 

            int l1 = (mid1 > 0) ? arr1[mid1 - 1] : INT_MIN;
            int r1 = (mid1 < n1) ? arr1[mid1] : INT_MAX;
            int l2 = (mid2 > 0) ? arr2[mid2 - 1] : INT_MIN;
            int r2 = (mid2 < n2) ? arr2[mid2] : INT_MAX;

            if (l1 <= r2 && l2 <= r1) {
                if (n % 2 == 1) return max(l1, l2);
                else return (max(l1, l2) + min(r1, r2)) / 2.0;
            } 
            else if (l1 > r2) {
                high = mid1 - 1;
            } else {
                low = mid1 + 1;
            }
        }
        return 0; 
    }
};


TC: O(log(min(N, M)))

SC: O(1)

