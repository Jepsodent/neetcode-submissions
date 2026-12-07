class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low , top = 0, len(matrix) - 1
        index = 0
        while low <= top: 
            row = low + (top - low) // 2 
            
            if matrix[row][0] <= target and target <= matrix[row][-1]: 
                index = row
                break
            elif target < matrix[row][0]: 
                top = row - 1
            elif target > matrix[row][-1]:
                low = row + 1
        
        left, right = 0, len(matrix[index]) - 1
        while left <= right: 
            middle = left + (right - left)// 2
            if matrix[index][middle] == target: 
                return True
            elif target < matrix[index][middle]: 
                right = middle - 1
            elif target > matrix[index][middle]: 
                left = middle + 1

        return False

        