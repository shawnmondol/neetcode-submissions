class Solution:
    def rob(self, nums: List[int]) -> int:
        rob, skip = 0, 0
        for n in nums:
            rob, skip = max(skip + n, rob), rob
        return rob