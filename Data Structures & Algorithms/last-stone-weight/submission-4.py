class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        weights = stones
        heapq.heapify_max(weights)
        while len(weights) > 1:
            x = heapq.heappop_max(weights)
            y = heapq.heappop_max(weights)
            if x != y:
                heapq.heappush_max(weights, abs(y - x))
        if len(weights) > 0:
            return weights[0]
        return 0