# prince = {p1, p2, p3} pi means ith day stock price
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/
#https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/solution/



# Leetcode Soluton O(n) https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/solution/
def maxprofit_solution1(prices):
    i = 0
    result = 0
    while i < len(prices) - 1:
        while i < len(prices) - 1 and prices[i] >= prices[i + 1]:
            i += 1
        valley = prices[i]

        while i < len(prices) - 1 and prices[i] <= prices[i + 1]:
            i += 1
        peak = prices[i]
        result += peak - valley

    return result

# Jun's greedy algorithm
def maxprofit_maxprofit_solution2(prices):
    if len(prices) < 2:
        return 0
    if len(prices) == 2:
        if prices[1] - prices[0] > 0:
            return prices[1] - prices[0]
        else:
            return 0

    max_profit = 0
    for index in range(1, len(prices), 1):
        diff = prices[index] - prices[index - 1]
        if diff > 0:
            max_profit += diff
    return max_profit
# https://zhuanlan.zhihu.com/p/92908822
def maxprofit_solution3(prices):
    if len(prices) < 2:
        return 0
    if len(prices) == 2:
        return prices[1] - prices[0] if prices[1] - prices[0] > 0 else 0

    # dp0[i]: 第i天结束，手头没有股票时的最大利润
    dp0 = [0 for _ in range(len(prices))]
    # dp1[i]: 第i天结束，手头有股票时的最大利润
    dp1 = [0 for _ in range(len(prices))]
    dp0[0] = 0
    dp1[0] = -prices[0]
    for i in range(1, len(prices)):
        dp0[i] = max(dp0[i - 1], dp1[i - 1] + prices[i]) # 没有股票，意味着卖掉赚钱所以+price[i]
        dp1[i] = max(dp1[i - 1], dp0[i - 1] - prices[i]) # 有股票，意味着花钱买入所以-price[i]

    return dp0[-1]
# from HW interview candidate
def maxprofit_solution3(prices):
    if len(prices) < 2:
        return 0
    if len(prices) == 2:
        return prices[1] - prices[0] if prices[1] - prices[0] > 0 else 0

    dp = [[0, 0] for _ in range(len(prices))] # i in 也可以，不过不需要i这个变量， 就用_代替
    dp[0][0] = 0
    dp[0][1] = -prices[0]

    for i in range(1, len(prices), 1):
        dp[i][0] = max(dp[i - 1][0], dp[i - 1][1] + prices[i])
        dp[i][1] = max(dp[i - 1][1], dp[i - 1][0] - prices[i])

    print(dp)
    # [-1][0] 表示取最后一行的第0个元素， [-1][-1]表示取最后一行的最后一个元素 [-1][1]表示取最后一行的第1个元素
    return dp[-1][0]

# from HW interview candidate
def maxprofit_solution4(prices):
    new_prices = [0] + prices

    f = [0 for i in range(len(new_prices))]

    result = 0
    for i in range(1, len(new_prices)):
        for j in range(1, i):
            f[i] = max(f[i], f[j - 1] + new_prices[i] - new_prices[j])
        result = max(result, f[i])

    return result


input_prices = [2, 21, 28, 6, 56]
# print(input_prices[::-1])
# print(input_prices)
print(maxprofit_solution1(input_prices))
#print(maxprofit(input_prices))


#
# Java
# class Solution {
#     public int maxProfit(int[] prices) {
#         int i = 0;
#         int valley = prices[0];
#         int peak = prices[0];
#         int maxprofit = 0;
#         while (i < prices.length - 1) {
#             while (i < prices.length - 1 && prices[i] >= prices[i + 1])
#                 i++;
#             valley = prices[i];
#             while (i < prices.length - 1 && prices[i] <= prices[i + 1])
#                 i++;
#             peak = prices[i];
#             maxprofit += peak - valley;
#         }
#         return maxprofit;
#     }
# }