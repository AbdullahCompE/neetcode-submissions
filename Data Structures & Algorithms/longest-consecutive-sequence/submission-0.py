class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniqueNums = set(nums)
        consecutive = 0
        for num in nums:
            if num in uniqueNums:
                if (num - 1) not in uniqueNums:
                    length = 1
                    while (num + length) in uniqueNums:
                        length += 1
                    consecutive = max(consecutive, length)
                    
        return consecutive