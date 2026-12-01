class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Given int arr nums and int val nums
        # Remove all occurences of val in arr in place
        # Leave arr with its first k elements not equal to val
        # Return int num k
        # K is number of elements in arr not equal to val
        # Preseve order of elements

        # [3, 2, 2 ,3], 3 - k = 2, [2, 2, _, _]
        # [0, 1, 2, 2, 3, 0, 4, 2], 2 -  k = 5, [0, 1, 3, 0, 4, _, _, _]
        # Deletion in static arrays
        # Delete and shift elements back

        # for each element in array
        # if element is equal to value
        # swap element to end of arr and decrement arr size

        # initialize arr size
        i, n = 0, len(nums)
        # loop through arr
        while i < n:
        # if element equal to value
            if nums[i] == val:
                l, r = i, i + 1
        # loop through rest of arr swapping 
                while r < n:
                    nums[l], nums[r] = nums[r], nums[l]
                    l, r = l + 1, r + 1
        # decrement arr size
                n -= 1
            else:
                i += 1
        
        return n
        