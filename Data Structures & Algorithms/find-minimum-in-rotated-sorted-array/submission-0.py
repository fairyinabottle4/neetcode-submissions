class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1
        res = 1001 # since max is 1000
        while l <= r:
            mid = (l + r) // 2

            if nums[mid] >= nums[l]:
                # search in right half
                res = min(nums[l], res)
                l = mid + 1

            elif nums[mid] < nums[r]:
                res = min(nums[mid], res)
                r = mid - 1
                
        return res
