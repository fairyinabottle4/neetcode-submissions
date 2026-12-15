class Twitter:

    def __init__(self):
        self.count = 0 # this acts as a timestamp
        self.tweetMap = defaultdict(list)  # userId -> list of [count, tweetIds]
        self.followMap = defaultdict(set)  # userId -> set of followeeId

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId]) # store both the timestamp and the tweet itself
        if len(self.tweetMap[userId]) > 10:
            self.tweetMap[userId].pop(0) # since we always want the top 10
        self.count -= 1 # Since we want the most recent (max) timestamp, and python uses a min heap, we need to decrement

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        self.followMap[userId].add(userId) # You need to add yourself to the follow list
        
        for followeeId in self.followMap[userId]: # go through all the accounts followed
            if followeeId in self.tweetMap: # if their tweet is in the total tweets
                index = len(self.tweetMap[followeeId]) - 1 # this is to help us get the most recent tweet, so it points to the last item in the array
                count, tweetId = self.tweetMap[followeeId][index] # get the tweet itself
                minHeap.append([count, tweetId, followeeId, index - 1]) # index - 1 because you are looking at the next tweet to get
        heapq.heapify(minHeap)

        while minHeap and len(res) < 10:
            count, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1]) 


        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)