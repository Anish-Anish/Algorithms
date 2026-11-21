Book Allocation Problem

        or 

similar to : --- Painters Partition Problem ---

Given an array nums of n integers, where 
nums[i] represents the number of pages in the i-th book, 
and m representing the number of students,
allocate all the books to the students so that each student gets at least one book,
each book is allocated to only one student, and the allocation is contiguous.

Allocate the books to m students in such a way that the 

-> maximum number of pages assigned to a student is minimized.

If the allocation of books is not possible, return -1.


Example 1

    Input: nums = [12, 34, 67, 90], m=2
    Output: 113

    Explanation: The allocation of books will be 12, 34, 67 | 90. One student
    will get the first 3 books and the other will get the last one.

Example 2

    Input: nums = [25, 46, 28, 49, 24], m=4
    Output: 71

    Explanation: The allocation of books will be 25, 46 | 28 | 49 | 24.

Constraints

  1 <= n, m <= 10^4
  1 <= nums[i] <= 10^5


------------------------------------------------------------------------------------------
        Note: 
            In this kinds of probles we need to find the low and high, 
            that is the most req skill i guess.
            caz from koko eating, bouquet, agressive cows, book allocation etc...
            
            uses this only.
------------------------------------------------------------------------------------------

Brute:

Approach : Linear search 

class Solution {
private:
    int countStudents(vector<int>& nums, int pages) {
        int n = nums.size();
        
        int students = 1;           // Greedy thinking 1st student takes 1st book
        int pagesStudent = 0;
        
        for (int i = 0; i < n; i++) {
            if (pagesStudent + nums[i] <= pages) {
                pagesStudent += nums[i];
            } else {
                students++;
                pagesStudent = nums[i];
            }
        }
        return students;
    }
public:
    int findPages(vector<int>& nums, int m) {
        int n = nums.size();
        
        if (m > n) return -1;

        int low = *max_element(nums.begin(), nums.end());
        int high = accumulate(nums.begin(), nums.end(), 0);

        for (int pages = low; pages <= high; pages++) {
            if (countStudents(nums, pages) <= m) {
                return pages;
            }
        }
        return low;
    }
};

------------------------------------------------------------------------------------------


Optimal 

Approach: Binar Search 



    class Solution {
    private:
        int countStudents(vector<int>& nums, int pages) {
            int n = nums.size();
            
            int students = 1;
            int pagesStudent = 0;
            
            for (int i = 0; i < n; i++) {
                if (pagesStudent + nums[i] <= pages) {
                    pagesStudent += nums[i];
                } else {
                    students++;
                    pagesStudent = nums[i];
                }
            }
            return students;
        }
    public:
        int findPages(vector<int>& nums, int m) {
            int n = nums.size();
            
            if (m > n) return -1;

            int low = *max_element(nums.begin(), nums.end());
            int high = accumulate(nums.begin(), nums.end(), 0);

            while (low <= high) {
                int mid = (low + high) / 2;
                int students = countStudents(nums, mid);
                if (students > m) {
                    low = mid + 1;
                }
                else {
                    high = mid - 1;
                }
            }
            return low;
        }
    };


TC: O(N log(Sum - Max))
    - N = size of array
    - log(Sum - Max) = binary search on answer


SC: O(1)
