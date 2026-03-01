
#https://leetcode.com/problems/combination-sum-ii/
# http://us.jiuzhang.com/problem/combination-sum-ii/
class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates = sorted(candidates)
        results = []
        result = []

        self.DFS(candidates, target, 0, results, result)
        return results

    def DFS(self, candidates, target, start, results, result):

        if target == 0:
            # deepcooy
            results.append(list(result))
            return

        for i in range(start, len(candidates)):
            if candidates[i] > target:
                continue
            # Note: Combination Sum I 里面可以省略这句话
            if i != start and candidates[i] == candidates[i - 1]:
                continue

            # [2] => [2,2]
            result.append(candidates[i])
            self.DFS(candidates, target - candidates[i], i + 1, results, result)
            # [2,2] => [2]
            result.pop()  # backtracking
