class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        waiting = [0]
        out = [0 for i in range(len(temperatures))]
        current = 0
        while waiting[-1] != len(temperatures) - 1:
            current += 1
            while waiting and temperatures[current] > temperatures[waiting[-1]]:
                out[waiting[-1]] = current - waiting[-1]
                waiting.pop()
            waiting.append(current)
        return out