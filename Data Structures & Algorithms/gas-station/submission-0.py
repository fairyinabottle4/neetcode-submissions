class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # sum of gas must be >= sum of cost, otherwise return -1
        if sum(gas) < sum(cost):
            return -1
        diff = [gas[i] - cost[i] for i in range(len(gas))]
        total = 0
        startPoint = -1
        for i in range(len(diff)):
            total += diff[i]
            if startPoint == -1 and total >= 0:
                startPoint = i
            if total < 0:
                total = 0
                startPoint = -1
            

        print(diff)
        print(total)
        return startPoint
        