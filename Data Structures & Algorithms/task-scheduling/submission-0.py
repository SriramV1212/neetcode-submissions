class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        count = {}

        for task in tasks:
            count[task] = 1 + count.get(task,0)

        
        heap = []
        queue = deque([])

        for value in count.values():
            heapq.heappush(heap,-value)

        
        time = 1

        while queue or heap:
            
            if queue and queue[0][1] <= time:
                process = queue.popleft()[0]
                heapq.heappush(heap,-process)

            
            if heap:
                freq = - heapq.heappop(heap)

                freq-=1

                if freq!=0:

                    next_time = time+n+1
                    queue.append((freq,next_time))

            time+=1

        return time-1
        