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
    def longestConsecutiveExtraSpace(self, nums: List[int]) -> int:
        seen = set()
        ret = 1
        curr_length = 1
        for elem in nums:
            if elem - 1 not in nums:
                curr_lenght = 1
                seen.add(elem)
            else:
                elem = elem + 1
                while elem in seen:
                    curr_length += 1
                    elem += 1
                ret = max(ret, curr_lenght)
        return ret





        