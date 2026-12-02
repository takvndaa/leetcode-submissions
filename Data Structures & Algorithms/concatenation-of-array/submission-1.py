class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Inputs: int arr nums
        # Output: int arr ans doubke size with repeating elements
        # Constraints: nums[i] 1:1001, nums.length 1:1000
        # Examples: [1,4,1,2], [1,4,1,2,1,4,1,2]
        # [22,21,20,1], [22,21,20,1,22,21,20,1]
        # Test Cases: [1], [1,1]
        # [1,10], [1, 10, 1, 10]
        # Brute force: Get len on nums, create ans with size double and copy over elements twice
        # Linear time, Linear Space
        # Most efficient solution

        n = len(nums)
        ans = [0] * (2 * n)
        for i in range(2 * n):
            ans[i] = nums[i % n]

        return ans
        