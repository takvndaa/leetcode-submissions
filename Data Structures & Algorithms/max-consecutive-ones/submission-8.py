class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # [0] - 
        # [1] - 1 *
        # [0, 0] - 0 
        # [0, 1] - 1
        # [1, 0] - 1
        # [1, 1] - 2
        
        # initialize res to zero
        # initialize two pointers to 0
        # move right pointer to first 1 within range
        # move left pointer to first 1 within range
        # move right pointer to left pointer plus one
        res = 0
        l, r = 0, 0
        n = len(nums)
        while r < n:
            while r < n and nums[r] == 0:
                r += 1
                l = r
            if l < n:
                r += 1
                res = max(res, r - l)

        return res

             


        