class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            # calculate mid
            m = l + (r - l )// 2

            if nums[m] == target:
                return m

            # left sorted portion
            # if l is less than mid
            if nums[l] <= nums[m]:
                # if target is more then mid or less than l
                if target > nums[m] or target < nums[l]:
                    l = m+1
                else:
                    r = m - 1
            # right sorted portion
            else:
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                else:
                    l= m + 1

        return -1
