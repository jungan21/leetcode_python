
# https://www.jiuzhang.com/problem/maximal-rectangle/
# https://leetcode.com/problems/maximal-square/
#https://leetcode.com/problems/maximal-square/solution/
# https://leetcode.com/problems/maximal-rectangle/

# https://www.jiuzhang.com/problem/maximal-square/
# https://www.jiuzhang.com/solution/maximal-rectangle/
#https://www.sysapi.com/article/262318.html
# https://blog.csdn.net/ccbrid/article/details/99768901

#https://leetcode.com/problems/maximal-square/


class Solution:
    """
    @param height: A list of integer
    @return: The area of largest rectangle in the histogram
    """

    def maximalRectangle(self, matrix):
        if not matrix:
            return 0

        max_rectangle = 0
        heights = [0] * len(matrix[0])
        for row in matrix:
            for index, num in enumerate(row):
                heights[index] = heights[index] + 1 if num else 0
            max_rectangle = max(
                max_rectangle,
                self.find_max_rectangle(heights),
            )

        return max_rectangle

    def find_max_rectangle(self, heights):
        indices_stack = []
        area = 0
        for index, height in enumerate(heights + [-1]):
            while indices_stack and heights[indices_stack[-1]] >= height:  # 如果列表尾部高度大于当前高度
                popped_index = indices_stack.pop()
                width = (index - indices_stack[-1] - 1) if indices_stack else index  # 如果列表为空，则宽度为index，否则为index-indices_stack[-1]-1
                area = max(area, width * heights[popped_index])

            indices_stack.append(index)  # 压入列表中

        return area