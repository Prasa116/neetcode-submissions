class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stone=[-stones for stones in stones]
        heapq.heapify(stone)
        while len(stones)>1:
            y=-heapq.heappop(stone)
            x=-heapq.heappop(stone)
            if y!=x:
                heapq.heappush(stones,-(y-x))
            if stones:
                return -stones[0]
        return 0
