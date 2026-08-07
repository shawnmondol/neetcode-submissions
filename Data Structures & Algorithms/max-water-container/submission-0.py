class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        highest_possible_area = self.getArea(len(heights), max(heights))
        l, r = 0, len(heights)-1
        while l < r:
            height = heights[r] if (heights[l] > heights[r]) else heights[l]
            distance = r - l
            area = self.getArea(distance, height)
            if area > max_area:
                max_area = area
            if heights[l] <= heights[r]:
                l += 1
            elif heights[l] >= heights[r]:
                r -= 1
            print(max_area)
        return max_area

    def getArea(self, distance: int, height: int) -> int:
        return distance * height