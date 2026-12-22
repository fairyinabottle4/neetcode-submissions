class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # we include the boundary 1s in the array
        nums = [1] + nums + [1]

        dp = {}
        
        def helper(l, r):
            # like a 2 pointer problem
            if l > r:
                return 0

            if (l, r) in dp:
                return dp[(l, r)]

            dp[(l, r)] = 0

            # for each number, treat it as the last value to be removed
            # therefore, the left and right markers represent the boundaries within which all other balloons are removed, and your coins calculation with the current balloon is done with balloons OUTSIDE of these markers. We do this for ALL numbers within the boundaries. 
            # in addition, we calculate the values of each number when we move the narrow the boundaries, so that we can obtain all possible results
            for i in range(l, r + 1):
                # calculate the actual coin value
                coins = nums[l - 1] * nums[i] * nums[r + 1]
                # add the values of moving either the left or right pointer
                coins += helper(l, i - 1) + helper(i + 1, r)
                # cache the maximum
                dp[(l, r)] = max(dp[(l, r)], coins)
            return dp[(l, r)]
            
        
        return helper(1, len(nums) - 2)