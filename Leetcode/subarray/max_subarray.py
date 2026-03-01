class Solution(object):
    def maxSubArray(self, nums):
        if nums is None:
            return 0

        if len(nums) == 1:
            return nums[0]

        global_max = nums[0]
        local_max = nums[0]
        for num in nums[1:]:
            local_max = max(num, local_max + num)
            global_max = max(global_max, local_max)
            print(local_max)
            print(global_max)
            print("============")


        print(global_max)
        return global_max


nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Solution().maxSubArray(nums)
