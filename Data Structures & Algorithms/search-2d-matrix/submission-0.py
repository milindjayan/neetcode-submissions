class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i, row in enumerate(matrix):
            found = self.binarySearch(row, target)
            if found:
                return True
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

        