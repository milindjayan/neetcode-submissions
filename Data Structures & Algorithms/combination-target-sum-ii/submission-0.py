class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:

        nums.sort()

        ret = []

        def dfs(i, curr_list, curr_sum):
            if curr_sum == target:
                ret.append(curr_list.copy())
                return
            if i > len(nums) - 1 or curr_sum > target:
                return 
            curr_list.append(nums[i])
            dfs(i + 1, curr_list, curr_sum + nums[i])

            curr_list.pop()
            while i < len(nums) - 1 and nums[i] == nums[i+1]:
                i += 1
            dfs(i + 1, curr_list, curr_sum)
        dfs(0, [], 0)
        return ret


        