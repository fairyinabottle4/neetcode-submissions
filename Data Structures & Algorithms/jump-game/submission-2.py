class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        # initial goal is the last element in the array
        goal = len(nums) - 1

        # start iteration from the last element to the first element
        for i in range(len(nums) - 1, -1 , -1):
            # if you can reach the goal from i
            if i + nums[i] >= goal:
                # move the goal to i
                goal = i
        # determine if the goal is at 0
        return goal == 0