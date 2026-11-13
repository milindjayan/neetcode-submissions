class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #sort the input array
        #fix one number - step 1
        #do the remaining steps - step2
        nums.sort()
        ret = []
        for i, elem in enumerate(nums):
            if elem > 0:
                break
            if i > 0 and nums[i-1] == nums[i]:
                continue
            ret.extend(self.twoSum(nums, i, (-1) * elem))
        return ret
        
    def twoSum(self, nums, ignore_index, target_sum):
        ret = []
        left = ignore_index + 1
        right = len(nums) - 1
        while left < right:
            curr_sum = nums[left] + nums[right]
            if curr_sum == target_sum:
                ret.append([nums[left], nums[right], (-1) * target_sum])
                while left < len(nums) - 1 and nums[left] == nums[left+1]:
                    left += 1
                while right >= 0 and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1
                right -= 1
            elif curr_sum < target_sum:
                left += 1
            else:
                right -= 1
        return ret


        
                
        