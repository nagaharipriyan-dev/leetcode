class Solution:
    def minCost(self, colors: str, neededTime: list[int]) -> int:
        count = 0

        for i in range(1, len(colors)):
            if colors[i] == colors[i-1]:
                count += min(neededTime[i], neededTime[i-1])
            
                neededTime[i] = max(neededTime[i], neededTime[i-1])
        
        return count