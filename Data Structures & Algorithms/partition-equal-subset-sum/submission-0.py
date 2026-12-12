class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)

        if total_sum % 2 == 1:
            return False
        
        target = total_sum // 2

        memo = {}
        
        def dfs(i, target):
            if target == 0:
                return True
            
            if i >= len(nums) or target < 0:
                return False
            
            if (i, target) in memo:
                return memo[(i, target)]
            
            memo[(i, target)] = dfs(i + 1, target) or dfs(i + 1, target - nums[i])

            return memo[(i, target)]
        
        return dfs(0, target)
            

            
            

        