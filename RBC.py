from collections import OrderedDict

#  List, Stack, Queue 初始化都是 [],
#       List， Stack, Queue.append(item)
#       Stack[-1]=Peek，Stack.pop()=Pop,
#       Queue[0]=Peek, Queue[0]=Pop

#       candidates = sorted(list(set(candidates))) set()去重复后，顺序会变化
#
#  tuble = ()
#  map = {key:value, key:value}
#
#
class RBC(object):

    def reverseString(self, s):
        # jiuzhang  results = s[::-1]
        results = ""
        # for i in range(len(s) -1, -1, -1):
        #     results += s[i]
        for char in s:
            results = char + results
        print(results)

    def count_chars(self, s):
        char_count = {}
        for char in s:
            char_count[char] = char_count.get(char, 0) + 1 # char 不存在就default位0
        print(char_count)
        return char_count

    def is_palindrome(self, s):

        i = 0
        j = len(s)-1

        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1

        return True

    def longest_unique_substring(s):
        """
        滑动窗口法 - 时间复杂度 O(n)，空间复杂度 O(min(m, n))
        m: 字符集大小，n: 字符串长度
        """
        char_index = {}  # 存储字符最近出现的位置
        max_length = 0  # 最长子串长度
        start = 0  # 窗口起始位置

        for index, char in enumerate(s):
            # 如果字符已存在，且其位置在窗口内
            if char in char_index and char_index[char] >= start:
                # 移动窗口起点到重复字符的下一个位置
                start = char_index[char] + 1

            # 更新字符的最新位置
            char_index[char] = index

            # 计算当前窗口长度并更新最大值
            current_length = index - start + 1
            max_length = max(max_length, current_length)

        return max_length

    def twoSumMap(self, nums, target):
        map = {}
        results = [-1, -1]
        for key, value in enumerate(nums):
            if target - value in map:
                results[0] = map[target-value]
                results[1] = key
            else:
                map[value] = key
        print(results)

    def isValidParentheses(self, string):
        bracket_map = {')': '(', ']':'[', '}':'{'}
        stack = []
        for char in string:
            if char in bracket_map.values():
                stack.append(char)
            elif char in bracket_map.keys():
                if not stack or stack.pop() != bracket_map[char]: # or relationship
                    return False
        print(len(stack))
        return len(stack)==0

    #  incremental stack
    def dailyTemperatures(self, temperatures):
        if not temperatures: return []
        result = [0] * len(temperatures) # generate list
        stack = []
        for index, value in enumerate(temperatures):
            while stack and stack[-1][0] < value: # [-1][0] 最后一个元素
                stack_top_index = stack.pop()[1]
                count = index - stack_top_index
                result[stack_top_index] = count

            stack.append((value, index))
            print(stack)

        print(result)
        return result


    def fibo(self, n):
        if n <= 1:
            return n

        return self.fibo(n-1) + self.fibo(n-2)

    def merge_sort(self, arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)


    def merge(self, left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i = i +1

            else:
                result.append(right[j])
                j +=1

        result.extend(left[i:])
        result.extend(right[j:])
        print(result)
        return result



# list max, min
    temperatures = [73,74,75,71,69,72,76,73]
    #print(max(temperatures), min(temperatures))

# lambda
    a = filter(lambda x: x % 2 == 1, temperatures)
    # print(list(a))

    b = map(lambda x: 2**x, [1,2, 4])
    # print(list(b))

    # sort list
    temperatures.sort() # change orginal list
    #sorted(temperatures) # generate a new list, then sort new list

# join all Strings in List
    strs = ["jun", "gan"]
    #print(" ".join(strs))

# tuple
    tup1= ("hello", "jun", 5)

# check String, List, Tuple empty OR not
#     name = "namestring"
#     if name:
#         print(name)
#     nameList = ["namelist", "j"]
#     if nameList:
#         #print(nameList)

# dict
    scores = {"jun": 100, "Aen":30}
    #print(scores.items())

    keys = ["jun", "Aen"]
    #print(sorted(keys))
    values = [100, 20]
    results = dict(zip(keys, values))

    #print(results)


# RBC().twoSumMap(nums, 6)
# print(RBC().isValidParentheses("()[]{"))

temperatures = [73,74,75,71,69,72,76,73]

#RBC().dailyTemperatures(temperatures)
#RBC().twoSum3(nums)
s = "mom"
print(RBC().is_palindrome(s))
#print(RBC().fibo(3))
#name = "jungan"
#print(name[::-1])


