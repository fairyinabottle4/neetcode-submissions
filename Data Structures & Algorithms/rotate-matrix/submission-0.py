class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # Reverse the matrix vertically
        matrix.reverse()
        # for i in range(len(matrix) // 2):
            # first_row = matrix[i]
            # matrix[i] = matrix[-i - 1]
            # matrix[-i - 1] = first_row
        # Transpose the matrix
        for i in range(len(matrix)):
            for j in range(i + 1, len(matrix)):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
                # this is the equivalent of
                # temp = matrix[i][j]
                # matrix[i][j] = matrix[j][i]
                # matrix[j][i] = temp