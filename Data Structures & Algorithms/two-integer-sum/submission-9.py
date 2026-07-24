class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsHash = {}

        for i, num in enumerate(nums):
            numsHash[num] = i

        for i, num in enumerate(nums):
            if (target - num) in numsHash and i != numsHash[target-num]:
                return [i, numsHash[target-num]]