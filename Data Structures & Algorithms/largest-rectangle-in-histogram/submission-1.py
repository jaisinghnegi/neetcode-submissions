class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0
        heights = heights + [0]
        for i ,x in enumerate(heights):
            while stack and heights[stack[-1]]>x:
                H = heights[stack.pop()]
                w = i - stack[-1] - 1 if stack else i
                best = max(best,H*w)
            stack.append(i)
        return best