class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()
        ret = 1
        curr_max = 1
        for i in range(1, len(nums)):
            print(nums[i])
            print(nums[i-1])
            if nums[i-1] + 1 == nums[i]:
                curr_max += 1
                ret = max(ret, curr_max)
            elif nums[i-1] == nums[i]:
                continue
            else:
                curr_max = 1
        return ret

        