class Solution:
    def productExceptSelf1(self, nums: List[int]) -> List[int]:
        left = [1 for _ in range(len(nums))]
        right = [1 for _ in range(len(nums))]
        
        for i in range(1, len(nums)):
            left[i] = left[i-1] * nums[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            right[i] = right[i+1]*nums[i+1]
        
        ret = []
        for i in range(len(nums)):
            ret.append(left[i] * right[i])
        return ret

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ret = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            ret[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            ret[i] *= suffix
            suffix *= nums[i]

        return ret
        

        