class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        fleets = 0
        times = []

        for i in range(len(position)):
            time = (target - position[i])/speed[i]
            times.append((position[i],time))


        times.sort(key=lambda x:x[0])

        last_fleet_time = 0

        i = len(times)-1

        while i>=0:
            if last_fleet_time == 0 or times[i][1] > last_fleet_time:
                fleets+=1
                last_fleet_time = times[i][1]

            i-=1

        return fleets
                


        