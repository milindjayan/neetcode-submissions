class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        while l <= r:
            middle = (l + r)//2
            middle_num = nums[middle]
            if middle_num == target:
                return middle
            elif middle_num < target:
                l = middle + 1
            else:
                r = middle - 1
        return -1 