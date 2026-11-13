class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0
        right = len(matrix) - 1
        while left <= right:
            middle = left + (right - left)//2
            curr_row = matrix[middle]
            left_most = curr_row[0]
            right_most = curr_row[-1]
            if left_most <= target <= right_most:
                return self.binarySearch(curr_row, target)
            elif target < left_most:
                right = middle - 1
            else:
                left = middle + 1
        return False
        
    
    def binarySearch(self, row, target):
        left = 0
        right = len(row) - 1
        while left <= right:
            middle = (left) + (right - left)//2
            middle_num = row[middle]
            if middle_num == target:
                return True
            elif middle_num < target:
                left = middle + 1
            else:
                right = middle - 1
        return False

        