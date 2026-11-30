from math import sqrt
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        closest_points = []
        heapq.heapify_max(closest_points)
        for point in points:
            distance = sqrt((point[0]**2) + (point[1]**2))
            new_point = [distance, point]
            heapq.heappush_max(closest_points, new_point)
            if len(closest_points) > k:
                heapq.heappop_max(closest_points)
        ans = []
        for point in closest_points:
            ans.append(point[1])
        return ans
        