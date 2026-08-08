class Solution:
    def rob(self, nums: List[int]) -> int:
        d0, d1 = 0,0
        for n in nums:
            d1, d0 = max(d0 + n, d1), d1
        return d1