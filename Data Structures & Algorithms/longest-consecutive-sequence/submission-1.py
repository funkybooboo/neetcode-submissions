class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if len(nums) == 0:
            return 0
        nums = sorted(set(nums))
        longest = 1
        current = 1
        last_num = nums[0]
        for num in nums[1:]:
            if num - 1 == last_num:
                current += 1
            else:
                current = 1
            longest = max(longest, current)
            last_num = num
        return longest