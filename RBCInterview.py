class RBCInterview(object):

    def LongestConsecutiveSequence(self, nums):
        result = []
        length = 0
        for num in nums:
            temp_result = []
            temp_result.append(num)

            down = num - 1
            while down in nums:
                temp_result.append(down)
                down -= 1

            up = num + 1
            while up in nums:
                temp_result.append(up)
                up += 1

            if len(temp_result) > len (result):
                result = temp_result
                length = len(temp_result)

        print((length, result))
        return length,  result

nums = [7, 9, 8, 100, 200] #  => [1, 2, 3] [1, 2,3, 100, 200]
#nums = [1]
RBCInterview().LongestConsecutiveSequence(nums)