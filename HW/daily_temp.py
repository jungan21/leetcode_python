class Solution(object):
    # wait number of days to get warmer temperature
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        if not temperatures: return []
        res = [0] * len(temperatures)
        stack = []
        # temperatures = [73,74,75,71,69,72,76,73]
        for index, val in enumerate(temperatures):
            while stack and stack[-1][0] < val: # [-1][0] 最后一个元素
                stack_top_index = stack.pop()[1]
                count = index - stack_top_index
                res[stack_top_index] = count
            stack.append((val, index))
            print(stack)

        print(res)
        return res

    def juntest(self, temperatures):
        # temperatures = [73,74,75,71,69,72,76,73]
        stack = []
        for index, val in enumerate(temperatures):
            stack.append((val, index))
        print(stack)
        print(stack[-1][0])
        print(stack.pop())

temperatures = [73,74,75,71,69,72,76,73]
Solution().dailyTemperatures(temperatures)


"""
Java version


class Solution {
    public int[] dailyTemperatures(int[] T) {
        int n = T.length;
        int[] result = new int[n];
        Stack<Integer> stack = new Stack<>(); // note: store indexes
        
        for (int i = 0; i < n; i++) {
            int num = T[i];
            // mono stack
            while (!stack.isEmpty() && num >= T[stack.peek()]) {
                int stackTopIndex = stack.pop();
                int interval = i - stackTopIndex;
                result[stackTopIndex] = interval;
                
            }
               
            stack.push(i);
        }
        
        return result;
    }
}

"""