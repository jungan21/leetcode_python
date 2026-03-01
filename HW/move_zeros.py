
def pushZerosToTest(arr, n):
    count = 0  # Count of non-zero elements

    for i in range(n):
        if arr[i] != 0:
            arr[count] = arr[i]
            count += 1

    while count < n:
        arr[count] = 0
        count += 1


def pushZerosToEnd222(arr, n):
    count = 0  # Count of non-zero elements

    for i in range(n):
        if arr[i] != 0:
            arr[count] = arr[i]
            count += 1

    while count < n:
        arr[count] = 0
        count += 1

def pushZerosToEnd(nums, n):
    i= 0
    del_num = 0
    for i in range(len(nums)):
        if  nums[i-del_num] == 0:
            zero = nums.pop(i-del_num)
            nums.append(zero)
            del_num +=1
        else:
            continue
    return nums


def pushZerosToFront(arr, n):
    count = len(arr)-1  # Count of non-zero elements

    for i in range(len(arr)-1, -1, -1):
        if arr[i] != 0:
            # here count is incremented
            arr[count] = arr[i]
            count -= 1

    while count >= 0:
        arr[count] = 0
        count -= 1


# Driver code
arr1 = [1, 9, 8, 4, 0, 0, 2, 7, 0, 6, 0, 9]
#arr2 = [1, 9, 8, 4, 0, 0, 2, 7, 0, 6, 0, 9]
n1 = len(arr1)
#n2 = len(arr2)
#arr1 = [1, 9, 8, 4, 2, 7,  6, 9，0, 0,0,0 ]


#print("Array after pushing all zeros to end of array:")
#print(arr1)

pushZerosToTest(arr1, n1)
print("Array after pushing all zeros to front of array:")
print(arr1)
