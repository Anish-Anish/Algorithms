Minimize Max Distance to Gas Station


Given a sorted array arr of size n, containing integer positions of n gas stations on the X-axis,
and an integer k, place k new gas stations on the X-axis.
The new gas stations can be placed anywhere on the non-negative side
of the X-axis, including non-integer positions.

Let dist be the maximum distance between adjacent gas stations after adding the k new gas stations.
Find the minimum value of dist.
Your answer will be accepted if it is within 1e-6 of the true value.


Example 1

    Input: n = 10, arr = [1, 2, 3, 4, 5, 6 ,7, 8, 9, 10], k = 10
    Output: 0.50000

    Explanation:
    One of the possible ways to place 10 gas stations is 
    [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10].
    Thus the maximum difference between adjacent gas stations is 0.5.
    Hence, the value of dist is 0.5.
    It can be shown that there is no possible way to add 10 gas stations in such a way that the value of dist is lower than this.

Example 2

    Input : n = 10, arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k = 1
    Output: 1.00000

    Explanation:

    One of the possible ways to place 1 gas station is [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].
    New Gas Station is at 11.
    Thus the maximum difference between adjacent gas stations is still 1.
    Hence, the value of dist is 1.
    It can be shown that there is no possible way to add 1 gas station in such a way that the value of dist is lower than this. 


Constraints
    10 <= n <= 5000 
    0 <= arr[i] <= 10^9
    arr is sorted in a strictly increasing order 
    0 <= k <= 10^5


--------------------------------------------------------------------------------------------------


Brute:

Approach : linear search 

class Solution {
public:
    double minimiseMaxDistance(vector<int>& arr, int k) {
        
        int n = arr.size(); 
        
        vector<int> howMany(n - 1, 0); 

        for (int gasStations = 1; gasStations <= k; gasStations++) {
            double maxSection = -1;
            int maxInd = -1;

            for (int i = 0; i < n - 1; i++) {
                double diff = arr[i + 1] - arr[i];
                double sectionLength = diff / (howMany[i] + 1);
                if (sectionLength > maxSection) {
                    maxSection = sectionLength;
                    maxInd = i;
                }
            }
            
            howMany[maxInd]++;
        }
        double maxAns = -1;
        for (int i = 0; i < n - 1; i++) {
            double diff = arr[i + 1] - arr[i];
            double sectionLength = diff / (howMany[i] + 1);
            maxAns = max(maxAns, sectionLength);
        }

        return maxAns;
    }
};

TC: O(K * N)
    - K = number of gas stations to be placed
    - N = size of array
SC: O(N)

--------------------------------------------------------------------------------------------------

Better:


Approach: slight modification in the Brute

class Solution {
public:
   
    long double minimiseMaxDistance(vector<int> &arr, int k) {
        int n = arr.size(); 
        
        vector<int> howMany(n - 1, 0); 
        
        priority_queue<pair<long double, int>> pq; 

        for (int i = 0; i < n - 1; i++) {
            pq.push({(long double)(arr[i + 1] - arr[i]), i});
        }

        for (int gasStations = 1; gasStations <= k; gasStations++) {
            auto tp = pq.top(); 
            pq.pop(); 
            
            int secInd = tp.second; 

            howMany[secInd]++;

            long double inidiff = (long double)(arr[secInd + 1] - arr[secInd]);
            long double newSecLen = inidiff / (long double)(howMany[secInd] + 1);

            pq.push({newSecLen, secInd});
        }
        return pq.top().first; 
    }
};

--------------------------------------------------------------------------------------------------


Optimal:


Aproach: Binary Search 


class Solution {
private:
    int numberOfGasStationsRequired(long double dist, vector<int> &arr) {
        int n = arr.size(); 
        int cnt = 0;
        for (int i = 1; i < n; i++) {
            
            int numberInBetween = ((arr[i] - arr[i - 1]) / dist);
            
            if ((arr[i] - arr[i - 1]) == (dist * numberInBetween)) {
                numberInBetween--;
            }
            
            cnt += numberInBetween;
        }
        return cnt;
    }
public:
    long double minimiseMaxDistance(vector<int> &arr, int k) {
        int n = arr.size(); 
        long double low = 0;
        long double high = 0;

        for (int i = 0; i < n - 1; i++) {
            high = max(high, (long double)(arr[i + 1] - arr[i]));
        }

        long double diff = 1e-6;
        while (high - low > diff) {
            long double mid = (low + high) / 2.0;
            int cnt = numberOfGasStationsRequired(mid, arr);

            if (cnt > k) {
                low = mid;
            } else {
                high = mid;         // here mid is set to both low and high bcz if we set high = mid - 1 we might miss many values 
            }
        }

        return high;
    }
};


TC: O(N * log(MaxDist/diff))
    - N = size of array
    - MaxDist = maximum distance between consecutive gas stations
    - diff = precision
SC: O(1)
