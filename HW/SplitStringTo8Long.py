


def solution_0():
    # line = sys.stdin.readline().strip().split()
    input_string = "2 abc 123456789"
    tokens = input_string.strip().split()[1:]
    res = []
    for token in tokens:
        while len(token) >= 8:
            res.append(token[:8])
            token = token[8:]
        if token:
            res.append(token + (8 - len(token)) * '0')

    print(" ".join(sorted(res)))

def solution_1():
    # line = sys.stdin.readline().strip()
    line = "2 abc 123456789"
    strList = line.split(" ")[1:]
    splitStrList = []
    for s in strList:
        length = len(s)
        while length > 8:
            splitStrList.append(s[:8])
            s = s[8:]
            length = length - 8
        splitStrList.append(s)

    for index, s in enumerate(splitStrList):
        length = len(s)
        if length < 8:
            s += "0" * (8 - length)
            splitStrList[index] = s

    ansList = sorted(splitStrList)
    ans = ""
    for index, s in enumerate(ansList):
        ans += s
        if index != len(ansList) - 1:
            ans += " "

    print(ans)



def solution_2():
    # line = sys.stdin.readline().strip().split()
    input_string = "2 abc 123456789"
    line = input_string.strip().split()

    n = int(line[0])
    s_list = line[1:]

    res = []
    for i in range(n):
        s = s_list[i]
        while len(s) % 8 != 0:
            s = s + '0'
        for j in range(0, len(s), 8):
            res.append(s[j:j + 8])
    res = sorted(res)

    out = ''
    for i, s in enumerate(res):
        if i == 0:
            out += s
        else:
            out += ' ' + s
    print(out)

solution_0()
solution_2()
