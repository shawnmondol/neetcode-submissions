class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #mapper = {"",join(sorted(string)): string for string in strs}
        mapper = {}
        for string in strs:
            key = "".join(sorted(string))
            if key not in mapper:
                mapper[key] = []
            mapper[key].append(string)
        return list(mapper.values())