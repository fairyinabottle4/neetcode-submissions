class Solution:
    def search(self, nums: List[int], target: int) -> int:

        l = 0
        r = len(nums) - 1
        pivot = len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            # pivot is where number is greater than next and smaller than prev
            if (mid < len(nums) - 1) and (nums[mid] > nums[mid+1]):
                pivot = mid
                break
            elif nums[mid] >= nums[l]: # everything to the right is sorted, so the pivot point must be on the left
                l = mid + 1
            else: # nums[mid] > nums[l]
                # pivot point on the right
                r = mid - 1
        maxNum = nums[pivot]
        if target == maxNum:
            return pivot
        if maxNum >= target and nums[0] <= target: #search to the left
            res = self.binarySearch(nums[0:pivot+1], target)
            return res            
        else: # search to the right
            res = self.binarySearch(nums[pivot+1:len(nums)], target)
            if res == -1:
                return res
            return res + pivot + 1

    def binarySearch(self, nums: List[int], target: int) -> int:

        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            elif target < nums[mid]:
                r = mid - 1
            else:    
                l = mid + 1
                
        return -1
        