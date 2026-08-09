class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return nums[0]
        return max(self.subRob(nums[:len(nums)-1]), self.subRob(nums[1:]))
    def subRob(self, nums: List[int]) -> int:
        d0, d1 = 0,0
        for n in nums:
            d1, d0 = max(d0 + n, d1), d1
        return d1