#https://leetcode.com/problems/combination-sum/
# http://us.jiuzhang.com/problem/combination-sum/


# list(combination)  与 combination[:] 效果一样都是深拷贝数组


class Solution:
    # @param candidates, a list of integers
    # @param target, integer
    # @return a list of lists of integers
    def combinationSum(self, candidates, target):
        candidates = sorted(list(set(candidates)))
        results = []
        self.dfs(candidates, target, 0, [], results)
        return results

    # 递归的定义：在candidates[start ... n-1] 中找到所有的组合，他们的和为 target
    # 和前半部分的 combination 拼起来放到 results 里
    # （找到所有以 combination 开头的满足条件的组合，放到 results）
    def dfs(self, candidates, target, start, combination, results):
        # 递归的出口：target <= 0 ，这个出口也可以写在下面for循环里面见下面dfs1
        if target < 0:
            return

        if target == 0:
            # deepcooy
            results.append(list(combination))
            return

        # 递归的拆解：挑一个数放到 combination 里
        for i in range(start, len(candidates)):
            # [2] => [2,2]
            combination.append(candidates[i])
            self.dfs(candidates, target - candidates[i], i, combination, results)
            # [2,2] => [2]
            combination.pop()  # backtracking

    def dfs0(self, candidates, target, tempSum, start, combination, results):
        if tempSum == target:
            results.append(combination[:])
            return

        for i in range(start, len(candidates)):

            if tempSum + candidates[i] > target:
                break

            combination.append(candidates[i])
            self.dfs(candidates, target, tempSum + candidates[i], i, combination, results)
            combination.pop()  # backtracking

    def dfs1(self, candidates, target, start, combination, results):

        if target == 0:
            # deepcooy
            results.append(list(combination))
            return

        # 递归的拆解：挑一个数放到 combination 里
        for i in range(start, len(candidates)):
            if candidates[i] > target:
                continue
            # [2] => [2,2]
            combination.append(candidates[i])
            self.dfs1(candidates, target - candidates[i], i, combination, results)
            # [2,2] => [2]
            combination.pop()  # backtracking

    # HW 候选人 答案，深入理解递归
    def dfs_2(self, candidates, target, start, combination, results):
        # 不能省略
        if start == len(candidates):
            return

        if target < 0:
            return

        if target == 0 and combination not in results:
            results.append(list(combination))
            return

        # 不选当前的数
        self.dfs(candidates, target, start + 1, combination, results)

        # 选当前的数， 下次还选当前的数
        combination.append(candidates[start])
        self.dfs(candidates, target - candidates[start], start, combination, results)
        combination.pop()

        # 选当前的数， 下次不选当前的数
        combination.append(candidates[start])
        self.dfs(candidates, target - candidates[start], start + 1, combination, results)
        combination.pop()