class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        r: list[int] = [1 for _ in nums]

        p: int = 1
        for i in range(len(nums)):
            r[i] = p
            p *= nums[i]

        s: int = 1
        for i in range(len(nums) - 1, -1, -1):
            r[i] *= s
            s *= nums[i]

        return r