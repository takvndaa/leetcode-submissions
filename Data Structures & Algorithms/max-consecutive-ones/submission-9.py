class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # nums length 1:100000, nums[i] == 0/1

        # [0] - 0, skip all, never count
        # [1] - 1, count 1
        # [0, 0] - 0, skip all, never count
        # [0, 1] - 1, skip zeros, count 1
        # [1, 0] - 1, count 1, skip zeros
        # [1, 1], 2, count consecutive ones
        # [1, 1, 0, 1, 1, 1], count consecutive ones, skip zeros, count consecutive ones, compare two counts, choose higher
        # [1, 0, 1, 1, 0, 1], count ones, skip zeros, start count again, compare counts choose higher, skip zeros count ones, compare counts and choose higher

        # Initialize result and pointers for counting
        res, l, r = 0, 0, 0
        n = len(nums)
        # Move right pointer while in range
        while r < n:
        # Move right pointer while in range and while its value is 0
            while r < n and nums[r] == 0:
                r += 1
            # Move left pointer to right pointer
                l = r
        # If left pointer in range increment right pointer by 1
            if l < n:
            # Update res to max between res and right - left
                r += 1
                res = max(res, r - l)

        # return res after loop

        return res

        