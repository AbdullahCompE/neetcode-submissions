class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dicti = {}

        for i in range(len(nums)):
            # dicti[nums[i]] = i
            difference = target - nums[i]
            for j in range(i + 1, len(nums)):
                if difference == nums[j]:
                    return [i, j]
            
            
