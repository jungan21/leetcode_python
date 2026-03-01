# https://leetcode.com/problems/frog-jump/
# http://us.jiuzhang.com/problem/frog-jump/
"""
A frog is crossing a river. The river is divided into some number of units,
and at each unit, there may or may not exist a stone.
The frog can jump on a stone, but it must not jump into the water.
Given a list of stones' positions (in units) in sorted ascending order,
determine if the frog can cross the river by landing on the last stone. Initially, the frog is on the first stone and assumes the first jump must be 1 unit.
If the frog's last jump was k units, its next jump must be either k - 1, k, or k + 1 units. The frog can only jump in the forward direction.

Example 1:

Input: stones = [0,1,3,5,6,8,12,17]
Output: true
Explanation: The frog can jump to the last stone by jumping 1 unit to the 2nd stone, then 2 units to the 3rd stone, then 2 units to the 4th stone, then 3 units to the 6th stone, 4 units to the 7th stone, and 5 units to the 8th stone.
Example 2:

Input: stones = [0,1,2,3,4,8,9,11]
Output: false
Explanation: There is no way to jump to the last stone as the gap between the 5th and 6th stone is too large.
"""


class Solution:
    """
    @param stones: a list of stones' positions in sorted ascending order
    @return: true if the frog is able to cross the river or false
    """

    def canCross(self, stones):
        # corner case
        if len(stones) <= 1:
            return True
        if not (stones[0] == 0 and stones[1] == 1):
            return False
        # 初始化dp数组
        dp = {}
        for stone in stones:
            dp[stone] = set()
        dp[0].add(1) # dp[0].add(0)也行
        # 动态规划
        for stone in stones:
            for step in dp[stone]:
                # step - 1
                if step > 1 and stone + step - 1 in dp:
                    dp[stone + step - 1].add(step - 1)
                # step
                if stone + step in dp:
                    dp[stone + step].add(step)
                # step + 1
                if stone + step + 1 in dp:
                    dp[stone + step + 1].add(step + 1)
        return len(dp[stones[-1]]) > 0
