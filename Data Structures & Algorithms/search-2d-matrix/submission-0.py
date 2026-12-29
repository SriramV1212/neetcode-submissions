class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0
        right = len(matrix)-1

        while left <= right:
            mid = (left+right)//2

            if target < matrix[mid][0]:
                right = mid-1
            elif target >= matrix[mid][0] and matrix[mid][0] <= target <= matrix[mid][-1]:
                exists = self.Binary_Search(matrix[mid],target)
                if exists:
                    return True
                else:
                    return False

            else:
                left = mid+1

        
        return False


    def Binary_Search(self,l,target) -> bool:

        left = 0
        right = len(l)-1

        while left <= right:
            mid = (left+right)//2

            if target == l[mid]:
                return True
            elif target < l[mid]:
                right = mid-1
            else:
                left = mid+1

        return False


        