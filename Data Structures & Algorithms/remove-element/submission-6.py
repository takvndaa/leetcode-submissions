class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # given int arr nums and int val
        # remove all occurences of val in nums
        # return k which is number of elements not equal to val

        # initialize valid arr len k to 0
        # for num in arr if num not val arr at k = num and move k
        
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k += 1
        
        return k
        