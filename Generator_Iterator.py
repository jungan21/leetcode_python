def fib(length):
    a, b = 0, 1
    n = 0
    while n < length:
        yield b
        a, b = b, a + b
        n += 1


gen = fib(10)


fibonacciList = []
while True:
    try:
        fibonacciList.append(next(gen))
    except StopIteration as e:
        print("生成器最后的返回值是：", e.value)
        break
print(fibonacciList)



# 一个列表
xiaoke = [2, 3, 4, 5]
# 生成器generator，类似于list，但是是把[]改为()
gen = (a for a in xiaoke)
for i in gen:
    print(i)
