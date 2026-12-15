class Solution:
    def rob(self, nums: List[int]) -> int:
        
        # edge case: only one house
        if len(nums) == 1:
            return nums[0]

        without_first_house = nums[1:]
        without_last_house = nums[:-1]
        without_first_cache = [None] * len(nums)
        without_last_cache = [None] * len(nums)

        def helper(i, arr, cache):
            if i >= len(arr):
                return 0
            
            if cache[i] is not None:
                return cache[i]
            rob = arr[i] + helper(i + 2, arr, cache)
            noRob = helper(i + 1, arr, cache)
            higher = max(rob, noRob)
            cache[i] = higher
            return higher

        res = max(helper(0, without_last_house, without_last_cache), helper(0, without_first_house, without_first_cache))
        return res