class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # sum of gas must be >= sum of cost, otherwise return -1
        if sum(gas) < sum(cost):
            return -1
        # for each position, calculate the difference between the gas available there and the cost required to get there
        diff = [gas[i] - cost[i] for i in range(len(gas))]
        total = 0
        startPoint = 0
        # we accumulate the total difference so far. If it turns negative that means that that start point is impossible, move on to another start point and reset the start point. If the total is >= 0, and the start point has not been set (initially set to -1), we assign the start point to i
        for i in range(len(diff)):
            total += diff[i]
            if total < 0:
                total = 0
                startPoint = i + 1
            
        return startPoint
        