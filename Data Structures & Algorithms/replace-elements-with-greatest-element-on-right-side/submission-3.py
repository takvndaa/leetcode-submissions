class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Inputs: int arr arr
        # Outputs: int arr arr, replace each element with greatest element to its right
        # Constraints: length of arr 1:10001 and arr[i] 1 to 100000
        # Examples: [2,4,5,3,1,2], [5,5,3,2,2,-1] 
        # [3,3], [3,-1]
        # Test Cases: [1], [-1]
        # [1, 1], [1, -1]
        # [2, 1], [1, -1]
        # [1, 2, 3], [3,3, -1]
        # [3, 2, 1], [2, 1, -1]
        # [3, 2, 5, 4, 3, 2, 1], [5,5,5,4,3,2,1]
        # Brute force: for each element replace the maximum starting from the next element to the end of the array
        # polynomial order 2 time and constant space
        # Efficient: Start from the back of the array
        # Initialize greatest to -1 and update after changing each element as you reverse through the arr

        n = len(arr) - 1
        greatest = -1
        while n > -1:
            temp = arr[n]
            arr[n] = greatest
            greatest = max(greatest, temp)
            n -= 1
        
        return arr

        