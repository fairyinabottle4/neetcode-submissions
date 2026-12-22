class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        # initial goal is the last element in the array
        goal = len(nums) - 1

        for i in range(len(nums) - 1, -1 , -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0