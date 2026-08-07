class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        vals = []
        for i in range(k):
            vals.append(freq.most_common()[i][0])
        return vals
