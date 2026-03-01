"""
某多处理器多道批处理系统一次允许将所有作业调入内存，且能并行执行，其并行数等于处理器个数。该系统采用SJF的调度方式（最短作业优先，系统在调度时，
总是优先调度执行处理时间最短的作业）。
现给定处理器个数m，作业数n, 每个作业的处理时间分别为t1,t2…tn。
当n>m时，首先处理时间短的m个作业进入处理器处理，其他的进入等待，当某个作业处理完成时，依次从等待队列中取处理时间最短的作业进入处理。
求系统处理完所有作业的耗时为多少？
注：不考虑作业切换的消耗。

输入2行，第一行为2个整数（采用空格分隔），分别表示处理器个数m和作业数n；第二行输入n个整数（采用空格分隔），表示每个作业的处理时长t1,t2…tn。0
<m,n<100，0<t1,t2…tn<100。

ouput:  处理从时长


sample input
3 5  # 3: processor number, 5 task number
8 4 3 1 10 # time for each task to finish

sample output
13
"""
import sys
def solution():
    # 3 5
    # 8 4 3 1 10
    # 读取第一行的n
    # line = sys.stdin.readline().strip().split()
    line = "3 5".strip().split()
    ts = [8, 4, 3, 1, 10]
    m, n = int(line[0]),  int(line[1])
    ts = [int(t) for t in ts]
    if m >= n:
        print(max(ts))
    else:
        ts = sorted(ts)
        arr = [ts[i] for i in range(m)]
        print(arr)
        for i in range(m, len(ts)):
            arr = sorted(arr)
            arr[0] += ts[i]
            print(arr)
        print(max(arr))

solution()


"""
Another candidate's Golang solution
package main

import (
	"fmt"
	"sort"
)
var (
	numOfProcesser int
	numOfJob int
	jobTimes []int
)
type MySlice struct {
	data []int
}
func main() {
	// if you type 3 5, then n = 2 means the input numbers
	n, _ := fmt.Scan(&numOfProcesser, &numOfJob)

	if n == 0 {
		return
	}
	jobTimes := make([]int, 0)
	for i := 0; i < numOfJob; i++ {
		x := 0
		fmt.Scan(&x)
		jobTimes = append( jobTimes, x)
	}
	ms := &MySlice{
		data: jobTimes,
	}
	fmt.Print(ms.data)

	//sort.Sort(ms)
	sort.Ints(jobTimes)
	fmt.Print(ms.data)
	fmt.Println(jobTimes)

	//当成2维数组来看，每一行其实就是一排机器，譬如3个机器，5个任务，第二行就是2个任务
	// 1 3 4
	// 8 10
	//col其实是找到最后一个数字所在的列号
	col := 0

	if numOfJob%numOfProcesser == 0 {
		col = numOfProcesser - 1
	} else {
		col = numOfJob%numOfProcesser - 1
	}
	fmt.Println("col: ", col)
	row := 0
	if numOfJob%numOfProcesser == 0 {
		row = numOfJob / numOfProcesser
	} else {
		row = numOfJob/numOfProcesser + 1
	}
	fmt.Println("row: ", row)
	res := 0
	for i := 0; i < row; i++ {
		res += ms.data[i*numOfProcesser+col]
		fmt.Println(res)
	}
	fmt.Println(res)
}
//func (ms *MySlice) Len() int {
//	return len(ms.data)
//}
//func (ms *MySlice) Less(i, j int) bool {
//	return ms.data[i] < ms.data[ j]
//}
//func (ms *MySlice) Swap(i, j int) {
//	ms.data[i], ms.data[ j] = ms.data[ j], ms.data[i]
//}


"""