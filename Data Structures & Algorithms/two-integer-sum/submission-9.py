class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapper = {}
        for index, val in enumerate(nums):
            diff = target - val
            if diff in mapper:
                return [mapper[diff], index]
            mapper[val] = index