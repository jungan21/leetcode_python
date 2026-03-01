from queue import PriorityQueue

class Comb:
    def __init__(self, word, times):
        self.times = int(times)
        self.word = word
    def __lt__(self, other):
        if self.times == other.times:
            return sum([ord(letter) for letter in self.word]) < sum([ord(letter) for letter in other.word])
        return self.times < other.times
    def __str__(self):
        return "Comb({p}, {n})".format(p=self.word, n=self.times)

class Solution:

    def are_same_type(self, letter1, letter2):
        return (str.isnumeric(letter1) and str.isnumeric(letter2)) or (str.isalpha(letter1) and str.isalpha(letter2))

    def get_answer_solution1(self, input):
        results = []
        index = 0
        curr = ""
        while index < len(input):
            if not index or self.are_same_type(input[index], input[index - 1]):
                curr += input[index]
            else:
                results.append(curr)
                curr = input[index]
            index += 1

        if curr:
            results.append(curr)

        combs = []
        for index in range(0, len(results), 2):
            combs.append(Comb(results[index], results[index + 1]))

        sorted_combs = sorted(combs)

        print("".join([comb.times * comb.word for comb in sorted_combs]))

    def get_answer_solution2(self, input):
        pq1 = PriorityQueue()

        results = []
        index = 0
        curr = ""

        while index < len(input):
            if not index or self.are_same_type(input[index], input[index - 1]):
                curr += input[index]
            else:
                results.append(curr)
                curr = input[index]
            index += 1

        if curr:
            results.append(curr)

        print(results)

        for index in range(0, len(results), 2):
            pq1.put(Comb(results[index], results[index + 1]))

        temp = ""
        while not pq1.empty():
            next_item = pq1.get()
            temp += (next_item.word * next_item.times)
            # join不对，必须用 += 拼接字符串
            #print(temp.join(pq.get().times * pq.get().word))
        print(temp)


#Solution().get_answer_solution1(a)
Solution().get_answer_solution2("a3b2")
