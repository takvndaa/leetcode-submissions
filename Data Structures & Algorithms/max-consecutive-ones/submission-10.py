class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Inputs: int arr nums 
        # Return: maximum number of consecutive ones
        # Constraints: nums[i] either 0 or 1, 1 <= nums.length <= 100,000

        # Examples:
        # [1,1,0,1,1,1], 3
        # Two ones at the beginning then 3 ones after the zero
        # [1,0,1,1,0,1], 2
        # Two consecutive ones starting at the middle

        # Test cases
        # [0], 0
        # [1], 1
        # [0, 1], 1
        # [1, 0], 1
        # [1, 1], 2
        
        # Solutions
        # Brute force: Keep track of lenth of each block of ones and return the maximum
        # Efficient: Update the maximum after counting consecutive ones in each block

        # Algorithm 
        # Initialize result as zero, and two pointers, l and r
        # While r in range loop through arr
        # While r in range and value at r is zero loop through arr
        # Update l to r
        # If l in range
        # While r in range and value at r is 1 loop through r
        # Update result to max of result and r - l
        # Return result at the end

        res = 0
        l , r = 0, 0
        n = len(nums)

        while r < n:
            while r < n and nums[r] == 0:
                r += 1
            l = r
            if l < n:
                while r < n and nums[r] == 1:
                    r += 1
                res = max(res, r  - l)

        return res