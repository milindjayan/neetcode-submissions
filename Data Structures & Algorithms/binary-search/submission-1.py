class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left = 0
        right = len(nums)
        while left < right:
            m = left + ((right - left)//2)
            if nums[m] > target:
                right = m
            else:
                left = m + 1
        return left - 1 if left > 0 and nums[left - 1] == target else -1

        