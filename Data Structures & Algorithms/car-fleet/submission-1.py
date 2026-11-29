class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        m = {}
        for i in range(len(position)):
            m[position[i]] = speed[i]
        sorted_positions = sorted(position)
        sorted_positions.reverse()
        arrival_times = [(target - pos) / m[pos] for pos in sorted_positions]
        curr_fleet_time = arrival_times[0]
        fleets = 1
        for time in arrival_times:
            if time > curr_fleet_time:
                fleets += 1
                curr_fleet_time = time
        return fleets
            