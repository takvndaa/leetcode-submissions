class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Inputs: int arr nums, int value k
        # Outputs: int k,  number of elements not equal to val
        # Constraints: val in 0:100, nums[i] in 0:51, nums.length 0:51
        # Examples [3,2,2,3], 2, [2,2]
        # [0,1,2,2, 3, 0, 4, 2], 5, [0,1,3,0,4]

        # Test Cases
        [0], 0 , 0
        [1, 1], 1, 0
        [0], 1, 1, [0]
        [0, 1], 1, 1, [0]
        [1, 0], 1, 1, [1]
        [1, 1], 0, 2, [1, 1]
        [0, 1, 2,], 2, 2, [0, 1]
        [0, 1, 2], 1, 2, [0, 2]
        [0, 1, 2], 0, 2, [1, 2]

        # Brute force: For each occcurence of val bubble it to the end of arr and then decrement size of arr, return final size of arr
        # Polynomial order 2 time, constant space
        # Efficient: Initialize valid arr size to zero
        # For each num in nums if it is not val place it in position and increment valid arr size
        # return valid arr size
        # linear time and constant space

        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k += 1
        return k
        