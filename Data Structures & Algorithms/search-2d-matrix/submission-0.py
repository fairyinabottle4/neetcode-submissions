class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        if len(matrix) == 0:
            return False
        correctIndex = self.binarySearchRow(matrix, target)
        rowToSearch = matrix[correctIndex]
        inMatrix = self.binarySearchTarget(rowToSearch, target)
        return inMatrix
        
    def binarySearchRow(self, matrix, target):

        low = 0
        high = len(matrix) - 1
        
        while low <= high:
            mid = (low + high) // 2
            first_elem = matrix[mid][0]
            last_elem = matrix[mid][-1]
            
            if target >= first_elem and target <= last_elem:
                return mid
            elif target < first_elem:
                high = mid - 1
            else: 
                low = mid + 1
        return -1

    def binarySearchTarget(self, nums, target):

        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] == target:
                return True
            elif nums[mid] < target:
                low = mid + 1
            else: 
                high = mid - 1
        return False