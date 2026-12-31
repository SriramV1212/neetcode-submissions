class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        heap = []
        res = []

        for i in range(len(points)):
            x,y = points[i]

            dist = x*x + y*y

            if len(heap) == k and dist < -heap[0][0]:
                heapq.heappop(heap)

            if not heap or len(heap) <k:
                heapq.heappush(heap,(-dist,i))


        for _,idx in heap:
            res.append(points[idx])

        return res
        