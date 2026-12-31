from collections import defaultdict
class Twitter:

    def __init__(self):
        self.time=0
        self.tweets=[]
        self.following={}
        

    def postTweet(self, userId: int, tweetId: int) -> None:

        self.time+=1
        self.tweets.append((self.time,userId,tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        answer=[]
        for time,user,tweet in reversed(self.tweets):
            if user==userId or user in self.following.get(userId,set()):
                answer.append(tweet)
        return answer
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId==followeeId:
            return
        if followerId not in self.following:
            self.following[followerId]=set()
        self.following[followerId].add(followeeId)    

    def unfollow(self, followerId: int, followeeId: int) -> None:
         if followerId  in self.following:
            
            self.following[followerId].discard(followeeId)
