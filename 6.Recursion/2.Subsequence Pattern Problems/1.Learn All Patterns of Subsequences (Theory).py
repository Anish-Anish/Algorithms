"""
Learn All Patterns of Subsequences (Theory)

Study notes for the adjacent TUF practice problems. The theory entry
currently shows an editorial placeholder on TUF.

At each index, choose to include the value or skip it. Both branches
advance to the next index, so the input order is preserved.

List results: explore both branches and copy each completed choice.
Find any match: combine branch results with OR so the search can stop
    once a branch succeeds.
Count matches: add both branch counts. Each path represents a different
    choice of indices, even if the resulting values are identical.

Example: [1, 2, 1], target 2. Take the middle 2 or take the two outer 1s.
The existence answer is true and the count is 2.

When all remaining values are positive, a negative remainder cannot
recover, and a zero remainder has exactly one completion: skip them all.
With zero or negative values, these early rules need to be reconsidered.

Related: Check if there exists a subsequence with sum K.
Related: Count all subsequences with sum K.

Source: https://takeuforward.org/learning/dsa/learn-all-patterns-of-subsequences
"""
