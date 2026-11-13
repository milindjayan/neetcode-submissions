class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        ret = []

        curr = []

        def combinations(i, curr_list, total):
            if total == target:
                ret.append(curr_list.copy())
                return
            if total > target or i > len(nums) - 1:
                return
            curr_list.append(nums[i])
            combinations(i, curr_list, total + nums[i])

            curr_list.pop()
            combinations(i + 1, curr_list, total)
        combinations(0, [], 0)
        return ret

