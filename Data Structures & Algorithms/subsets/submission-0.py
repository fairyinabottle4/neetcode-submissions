class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        
        def helper(i):
            # base case
            if i >= len(nums):
                res.append(subset.copy())
                return 

            subset.append(nums[i])
            helper(i + 1) # this is like the lft branch
            
            subset.pop()
            helper(i + 1)
        
        helper(0)
        return res
