class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        boo = [False] * len(nums)
        
        def helper():

            if len(subset) == len(nums):
                res.append(subset.copy())
                return 

            for j in range(len(nums)):

                if not boo[j]:
                    subset.append(nums[j])
                    boo[j] = True
                    helper()
                    subset.pop()
                    boo[j] = False
                    # helper()

        
        helper()
        return res
