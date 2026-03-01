import sys

# https://www.jiuzhang.com/problem/maximal-rectangle/
# https://leetcode.com/problems/maximal-square/
#https://leetcode.com/problems/maximal-square/solution/
# https://leetcode.com/problems/maximal-rectangle/

# https://www.jiuzhang.com/problem/maximal-square/
# https://www.jiuzhang.com/solution/maximal-rectangle/
#https://www.sysapi.com/article/262318.html
# https://blog.csdn.net/ccbrid/article/details/99768901

#https://leetcode.com/problems/maximal-square/

def helper(array):
    stack = []
    result = 0
    for i in range(len(array)):
        while stack and array[i] < array[stack[-1]]:
            idx = stack.pop()
            width = i - stack[-1] - 1
            height = array[idx]
            if width == height:
                result = max(result, width * height)
        stack.append(i)
    return result


def max_area_interview(matrix):
    if not matrix:
        return 0
    if not matrix[0]:
        return 0
    row, col = len(matrix), len(matrix[0])
    #cnts = [0] * (col + 2)
    cnts = [0] * (col+2)
    result = 0
    for i in range(row):
        for j in range(col):
            if matrix[i][j] == 1:
                cnts[j+1] += 1
            else:
                cnts[j+1] = 0
        print(cnts)
        ans = helper(cnts)
        result = max(result, ans)
        #print(result)
    return result


# for i in range(3):
#     line = input()
#     line = [int(i) for i in line]
#     array.append(line)
#[["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
array = []
line1 = [1, 0, 1, 0, 0]
line2 = [1, 0, 1, 1, 1]
line3 = [1, 1, 1, 1, 1]
line4 = [1, 0, 0, 1, 0]
array.append(line1)
array.append(line2)
array.append(line3)
array.append(line4)
print(array)
print(max_area_interview(array))