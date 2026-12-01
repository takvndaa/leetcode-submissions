class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # given int arr arr 
        # return int arr with every element replaced by greatest element to its right
        # brute force polynoial time loop from begining and inner loop to find biggest
        # linear time solution start from back

        # initialize greatest to -1
        # loop through arr in reverse
        # if num is greater than greatest update greatest to num
        # update num to greatest

        greatest = -1
        n = len(arr) - 1
        while n > -1:
            temp = greatest
            if arr[n] > greatest:
                greatest = arr[n]
            arr[n] = temp
            n -= 1

        return arr
                
        