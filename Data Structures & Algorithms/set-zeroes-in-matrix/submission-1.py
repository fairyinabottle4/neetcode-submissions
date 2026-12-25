class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        # this variable covers purely the top row
        zeroTopRow = False

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                if matrix[i][j] == 0:
                    if i == 0:
                        zeroTopRow = True # special case for the top row
                        break # no need to consider the rest of the top row
                    matrix[0][j] = 0 # assign the top row same col to be 0
                    matrix[i][0] = 0 # assign the first col same row to be 0
        
        # at this point we should have the intermediate matrix
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[i])):
                if matrix[i][0] == 0 or matrix[0][j] == 0: # zero the row
                    matrix[i][j] = 0

        if matrix[0][0] == 0:
            for i in range(len(matrix)):
                matrix[i][0] = 0                    

        if zeroTopRow:
            for j in range(len(matrix[0])):
                matrix[0][j] = 0

                
                

