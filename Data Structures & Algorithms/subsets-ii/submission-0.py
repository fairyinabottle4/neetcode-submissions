class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        res = []
        subset = []
        nums.sort()

        def helper(i):
            if i >= len(nums):
                res.append(subset.copy())
                return

            subset.append(nums[i])
            helper(i + 1)
            potential_duplicate = nums[i]
            while i < len(nums) and nums[i] == potential_duplicate:
                i += 1

            subset.pop()
            helper(i)
        
        helper(0)

        return res
            
            
        