"""
：在字符串中找出连续最长的数字串 | 时间限制：1秒 | 内存限制：65536K | 语言限制： 不限
【在字符串中找出连续最长的数字串】请在一个字符串中找出连续最长的数字串，并返回这个数字串；如果存在长度相同的连续数字串，返回最后一个。
注意：数字串是由数字和“.”组成的（长度包括“.”在内），“.”的两边必须是数字，比如：
数字串“1234”的长度小于数字串“00055”；数字串“1234.56789”的长度大于数字串“123456789”

input:  abcd123.4567.890.123
output: 4567.890

"""
import sys


def solution1():
    # line = sys.stdin.readline().strip()
    line = "abcd123.4567.890.123"
    count = 0
    maxCount = 0
    maxSubStr = ""
    subStr = ""
    for index, ch in enumerate(line):
        if '0' <= ch <= '9':
            count += 1
            subStr += ch
        elif ch == '.':
            if count == 0:
                continue
            # and count > 0 and index + 1 < len(line) and '0' <= line[index + 1] <= '9'
            if "." in subStr:
                # 无效字符
                if subStr.endswith("."):
                    subStr = subStr[:-1]
                    count -= 1
                if count >= maxCount:
                    maxCount = count
                    maxSubStr = subStr
                if "." in subStr:
                    subStr = subStr[subStr.index(".") + 1:]
                    subStr += ch
                    count = len(subStr)
                else:
                    subStr = ""
                    count = 0
                continue

            count += 1
            subStr += ch
        else:
            if subStr.endswith("."):
                subStr = subStr[:-1]
                count -= 1
            # 无效字符
            if count >= maxCount:
                maxCount = count
                maxSubStr = subStr
            count = 0
            subStr = ""
        if subStr.endswith("."):
            subStr = subStr[:-1]
            count -= 1
        if count >= maxCount:
            maxSubStr = subStr

        print(maxSubStr)


def solution2():
    # line = sys.stdin.readline().strip()
    line = "abcd23.455c.556b67.8ab90.12bc3"
    # line = "abcd12345ed125ss123456789"

    print(len(line))
    max_len = 0
    max_start_index = 0
    for index, ch in enumerate(line):
        if '0' <= ch <= '9':
            temp_len = 0  # 临时连续最长数字串的长度temp_len
            temp_start_index = index
            while temp_start_index < len(line) \
                    and ('0' <= line[temp_start_index] <= '9' or line[temp_start_index] == '.'):
                temp_len += 1
                temp_start_index += 1

            if temp_len >= max_len:
                max_len = temp_len
                max_start_index = index

    temp_max_subStr = line[max_start_index:max_start_index + max_len]
    print(temp_max_subStr)

    temp_max_subStr_array = temp_max_subStr.strip('.').split('.')
    print(temp_max_subStr_array)
    result = ""
    for i in range(0, len(temp_max_subStr_array) - 1):
        temp_result = temp_max_subStr_array[i] + '.' + temp_max_subStr_array[i+1]
        if len(temp_result) >= len(result):
            result = temp_result

    print(result)


solution2()

# solution1()
