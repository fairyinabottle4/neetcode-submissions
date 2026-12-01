class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        high = max(piles)
        low = 1
        res = 0
        while low <= high:
            mid = (high + low) // 2
            total_time = 0
            for pile in piles: 
                pile_time = (pile + mid - 1) // mid 
                total_time += pile_time
            if total_time <= h:
                res = mid
                high = mid - 1
            else: 
                low = mid + 1
             
        return res
        