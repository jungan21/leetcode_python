rows = []
while True:
    try:
        rows.append(input())
    except:
        break
rows = rows[1:]


# 当输入最后一行并回车后，按组合键ctrl+D

class Row:
    # fruit_item = None

    def __init__(self, fruit, number, weight):
        self.fruit = fruit
        self.number = number
        self.weight = weight

    def __lt__(self, other):
        if self.fruit == other.fruit:
            if self.weight == other.weight:
                return self.number < other.number
            return self.weight < other.weight
        return self.fruit < other.fruit

    def __str__(self):
        return "Row({p}, {n}, {q})".format(p=self.fruit, n=self.number, q=self.weight)


class Solution:

    def get_answer(self, rows):
        fruit_item = {}
        results = []

        for index, row in enumerate(rows):
            fruit, number, weight = row.split()
            # if fruit not in fruit_item:
            #     fruit_item[fruit] = index
            results.append(Row(fruit, number, weight))

        # // print(fruit_item)

        # Row.fruit_item = fruit_item
        results.sort()
        for result in results:
            print(" ".join([result.fruit, result.number, result.weight]))


rows1 = []
rows1.append("Apple 1 80")
rows1.append("Apple 2 62")
rows1.append("Apple 4 73")
rows1.append("Orange 4 65")
rows1.append("Orange 1 90")
rows1.append("Apple 3 91")
rows1.append("Orange 3 88")
rows1.append("Orange 5 90")

Solution().get_answer(rows)
