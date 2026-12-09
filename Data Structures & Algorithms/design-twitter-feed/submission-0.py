from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.userFollowing = defaultdict(set)
        self.userTweets = defaultdict(list)
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.userTweets[userId].append((self.time, tweetId))
        self.time -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:

        min_heap = []

        for followeeId in self.userFollowing[userId] | {userId}:
            if followeeId in self.userTweets:
                index = len(self.userTweets[followeeId]) - 1
                time, tweetId = self.userTweets[followeeId][index]
                min_heap.append([time, tweetId, index - 1, followeeId])
        
        heapq.heapify(min_heap)

        result = []

        while min_heap and len(result) < 10:
            _, tweetId, next_index, followeeId = heapq.heappop(min_heap)
            result.append(tweetId)
            if next_index >= 0:
                time, tweetId = self.userTweets[followeeId][next_index]
                heapq.heappush(min_heap, [time, tweetId, next_index - 1, followeeId])
        return result




        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.userFollowing[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
       self.userFollowing[followerId].discard(followeeId)
        
        
