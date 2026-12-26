class Solution:
    def kthLargestValue(self, matrix, k):
        m = len(matrix)
        n = len(matrix[0])
        values = []
        for i in range(m):
            for j in range(n):
                up = matrix[i-1][j] if i > 0 else 0
                left = matrix[i][j-1] if j > 0 else 0
                diagonal = matrix[i-1][j-1] if i > 0 and j > 0 else 0
                matrix[i][j] ^= up ^ left ^ diagonal
                values.append(matrix[i][j])
        values.sort(reverse=True)
        return values[k-1]
matrix = [[5, 2], [1, 6]]
k = 1
obj = Solution()
result = obj.kthLargestValue(matrix, k)
print(result)