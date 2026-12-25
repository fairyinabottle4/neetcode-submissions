class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []

        # we initialise 4 boudary markers
        left, right = 0, len(matrix[0]) # column 
        top, bottom = 0, len(matrix) # row

        # the loop terminates when either left crosses right or top crosses bottom
        while left < right and top < bottom:
            # get every i in the top row
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1 # shift top down by 1

            # get every i in the right col
            for i in range(top, bottom):
                res.append(matrix[i][right - 1]) # subtract by 1 as right is OOB

            right -= 1 # shift left by 1

            if not (left < right and top < bottom):
                break
            
            # get every i in the bottom row
            for i in range(right - 1, left - 1, -1): 
                # go right to left in reverse order. left-1 as in python it's non inclusive
                res.append(matrix[bottom - 1][i])
            
            bottom -= 1

            # get every i in the left col
            for i in range(bottom - 1, top - 1, -1):
                res.append(matrix[i][left])

            left += 1

        return res

