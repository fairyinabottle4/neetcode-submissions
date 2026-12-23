class Solution:
    def jump(self, nums: List[int]) -> int:
        res = 0
        # initially, l and r both start at 0, representing the first number in the array
        l = r = 0

        # BFS style solution, need different levels, perform loops within each level. We are able to increment r as long as it is not at the last index. 
        while r < len(nums) - 1:
            furthest = 0
            for i in range(l, r + 1):
                furthest = max(furthest, i + nums[i])
            l = r + 1
            r = furthest
            res += 1
        return res
        