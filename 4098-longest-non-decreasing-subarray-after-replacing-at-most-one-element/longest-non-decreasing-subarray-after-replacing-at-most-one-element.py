class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n<=1:
            return n
            
        left = [1] * n
        right = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                left[i] = left[i-1] + 1
            rightIndex = n-1-i
            if nums[rightIndex] <= nums[rightIndex + 1]:
                right[rightIndex] = right[rightIndex+1] + 1
        res = min(n, max(left) + 1)
        for i in range(1, n-1):
            if nums[i-1] <= nums[i+1]:
                res = max(res, left[i-1] + right[i+1] + 1)
        res = max(res, right[1] + 1 , left[n-2] + 1)
        return res