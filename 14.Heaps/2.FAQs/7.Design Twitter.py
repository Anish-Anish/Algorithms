"""
Design Twitter

Create a simplified version of a social media platform similar to Twitter. Users
should be able to post tweets, follow or unfollow other users, and view the 10
most recent tweets in their news feed.

Implement the Twitter class as follows:

Twitter() initializes the twitter object

void postTweet(int userId, int tweetId) It composes a new tweet with ID tweetId
by the user userId. All tweetId's will be unique.

List<Integer> getNewsFeed(int userId) Retrieves the 10 most recent tweet IDs in
the user's news feed. The news feed should only show posts from users the user
follows or from the user themself, with tweets arranged from most recent to
least recent.

void follow(int followerId, int followeeId) The user with ID followerId started
following the user with ID followeeId. Input will be given such that user with
followerId will not be following user with followeeID at the time of function
call.

void unfollow(int followerId, int followeeId) The user with ID followerId
unfollowed the user with ID followeeId. Input will be given such that user with
followerId will be following user with followeeID at the time of function call.

Example 1:
    Input: [postTweet(1, 2), postTweet(2, 6), getNewsFeed(1), follow(1, 2),
        getNewsFeed(1), unfollow(1, 2), postTweet(1,7), getNewsFeed(1)]
    Output: [null, null, [2], null, [6, 2], null, [7, 2]]
    Explanation:
        postTweet(1, 2): User with userId 1 posts tweet with tweetId 2.
        postTweet(2, 6): User with userId 2 posts tweet with tweetId 6.
        getNewsFeed(1): Outputs feed of userId 1 = [2].
        follow(1, 2): User with userId 1 follows user with userId 2.
        getNewsFeed(1): Outputs feed of userId 1 = [6, 2], it contains the news
        of userId 2 as well.
        unfollow(1, 2): User with userId 1 unfollows user with userId 2.
        postTweet(1,7): User with userId 1 posts tweet with tweetId 7.
        getNewsFeed(1): Outputs feed of userId 1 = [7, 2].

Example 2:
    Input: [follow(2, 1), follow(1, 2), postTweet(1, 6), getNewsFeed(1),
        getNewsFeed(2), unfollow(2, 1), getNewsFeed(2)]
    Output: [null, null, null, [6], [6], null, []]
    Explanation:
        follow(2, 1): User with userId 2 follows user with userId 1.
        follow(1, 2): User with userId 1 follows user with userId 2.
        postTweet(1, 6): User with userId 1 posts tweet with tweetId 6.
        getNewsFeed(1): Outputs feed of userId 1 = [6].
        getNewsFeed(2): Outputs feed of userId 2 = [6]. This includes tweets of
        userId 1 as well.
        unfollow(2, 1): User with userId 2 unfollows user with userId 1.
        getNewsFeed(2): Outputs feed of userId 2 = [], its empty as userId 2 no
        longer follows userId 1.

Constraints:
    1 <= Number of instructions <= 10^4
    0 <= tweetId<= 10^4
    1 <= Number of UserId, followerId, followeeId <= 500
    tweetId will all be unique
    followerId != followeeId on the same call
    All input will be valid

Worked example:
    1. User 1 posts tweet 5 and user 2 later posts tweet 8.
    2. Once user 1 follows user 2, their news feed begins [8, 5].

Source:
https://takeuforward.org/practice/dsa/design-twitter
"""

# =====================================================
# Solution:
# Approach: Merge users' recent posts by timestamp.
# Pattern: Only the newest unconsumed post per followed user is a candidate.


class Twitter:
    """
    Steps:
    - Stores all tweets in the order they were posted.
    - Keeps track of whom each user follows.
    - Append {tweetId, userId} to tweetList.

    Related: Hand of Straights.
    """

    def __init__(self):
        self.user = [set() for _ in range(501)]
        self.tweets = []  # (tweetId, userId)

    def postTweet(self, userId, tweetId):
        self.tweets.append((tweetId, userId))

    def getNewsFeed(self, userId):
        ans = []
        for tweetId, author in reversed(self.tweets):
            if author == userId or author in self.user[userId]:
                ans.append(tweetId)
            if len(ans) == 10:
                break
        return ans

    def follow(self, followerId, followeeId):
        self.user[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.user[followerId].discard(followeeId)

# SC: O(T).
