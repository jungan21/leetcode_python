class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        values = {}
        for idx, value in enumerate(nums):
            if target - value in values:
               print(values[target - value], idx)
                # return [values[target - value], idx]
               return
            else:
                values[value] = idx



    def twoSumJun(self, nums, target):
        map = {}
        results = [-1, -1]

        for key, value in enumerate(nums):
            if target - value in map:
                results[0] = map[target-value]
                results[1] = key
            else:
                map[value] = key

        print(results)


    def twoSum1(self, nums, target):
        nums.sort()
        print(nums)
        l = 0
        r = len(nums) - 1
        while l < r:
            if nums[l] + nums[r] == target:
                print(l, r)
                return [l, r]
            if nums[l] + nums[r] > target:
                r -= 1
            else:
                l += 1

    def twoSum2(self, nums, target):
        l = 0
        r = len(nums) - 1
        while l <= r:
            if nums[l] + nums[r] == target:
                print(l, r)
                return [l, r]
            r -= 1
            if r == l:
                l += 1
                r = len(nums) - 1

    def twoSum3(self, nums, target):
        # Slicing Operator
        print(nums[::-1])

nums = [3,2,4]
Solution().twoSumJun(nums, 6)


