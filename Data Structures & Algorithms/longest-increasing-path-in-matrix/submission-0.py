class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        seen = set()

        memo = {}

        def dfs(row, col):
            if (row, col) in memo:
                return memo[(row, col)]
            explorations = 0
            for x, y in directions:
                new_x, new_y = row + x, col + y
                if 0 <= new_x < len(matrix) and 0 <= new_y < len(matrix[0]) and matrix[new_x][new_y] > matrix[row][col]:
                    result = dfs(new_x, new_y)
                    explorations = max(explorations, result)
            memo[(row, col)] = 1 + explorations
            return 1 + explorations
            
        
        ret = 1
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                ret = max(ret, dfs(i, j))
                seen.clear()
        
        return ret
