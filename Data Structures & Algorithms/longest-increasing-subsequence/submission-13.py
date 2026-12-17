class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        cache = [[None] * (len(nums) + 1) for _ in range(len(nums))]
        def helper(i, j):
            # i is the current index
            # j is the previous chosen element
            if i >= len(nums):
                return 0
            if cache[i][j + 1] is not None:
                return cache[i][j + 1]
            if nums[i] > nums[j] or j == -1:
                include = 1 + helper(i + 1, i)
                dontInclude = helper(i + 1, j)
                res = max(include, dontInclude)
                cache[i][j + 1] = res
                return res
            else: 
                res = helper(i + 1, j)
                cache[i][j + 1] = res
                return res
        

        return helper(0, -1)