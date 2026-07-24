class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dicti = {}

        for i, n in enumerate(nums):
            dicti[nums[i]] = i

        for i, n in enumerate(nums):
            difference = target - nums[i]
            
            if difference in dicti and i != dicti[difference]:
                return [i, dicti[difference]]
