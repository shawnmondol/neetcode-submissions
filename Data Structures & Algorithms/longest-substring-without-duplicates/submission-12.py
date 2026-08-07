class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        counter = {}
        max_length = 0
        l, r = 0, 0

        while r < len(s):
            if s[r] not in counter:
                counter[s[r]] = 1
                r += 1
            else:
                max_length = max(max_length,len(counter))
                while s[r] in counter:
                    first_key = next(iter(counter))
                    del counter[first_key]
                counter[s[r]] = 1
                r += 1
        max_length = max(max_length,len(counter))    
        return max_length