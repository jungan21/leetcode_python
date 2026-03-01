"""
：在字符串中找出连续最长的数字串 | 时间限制：1秒 | 内存限制：65536K | 语言限制： 不限
【在字符串中找出连续最长的数字串】请在一个字符串中找出连续最长的数字串，并返回这个数字串；如果存在长度相同的连续数字串，返回最后一个。
注意：数字串是由数字和“.”组成的（长度包括“.”在内），“.”的两边必须是数字，比如：
数字串“1234”的长度小于数字串“00055”；数字串“1234.56789”的长度大于数字串“123456789”

input:  abcd123.4567.890.123
output: 4567.890

"""
import sys


# https://blog.csdn.net/weixin_42449444/article/details/90137521
def solution():
    # line = sys.stdin.readline().strip()
    # line = "abcd123.4567.890.123"
    line = "abcd12345ed125ss123456789"
    print(len(line))
    max_len = 0
    start_index = 0
    for index, ch in enumerate(line):
        if '0' <= ch <= '9':
            temp_len = 0  # 临时连续最长数字串的长度temp_len
            temp_start_index = index
            while '0' <= line[temp_start_index] < '9' and temp_start_index < len(line):
                temp_len += 1
                temp_start_index += 1

            if temp_len > max_len:
                max_len = temp_len
                start_index = index

    print(start_index)
    print(max_len)
    print(line[start_index:start_index + max_len + 1])



solution()
