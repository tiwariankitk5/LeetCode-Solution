class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0

        cols = len(matrix[0])
        heights = [0] * (cols + 1)  # Extra 0 at the end acts as a sentinel
        max_area = 0

        for row in matrix:
            for c in range(cols):
                heights[c] = heights[c] + 1 if row[c] == "1" else 0

            stack = [-1]
            for c in range(cols + 1):
                while heights[c] < heights[stack[-1]]:
                    h = heights[stack.pop()]
                    w = c - stack[-1] - 1
                    max_area = max(max_area, h * w)
                stack.append(c)

        return max_area