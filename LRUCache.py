from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.capacity = capacity

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        print(self.cache)

        return self.cache[key]



    def set(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)

        print(self.cache)

cache = LRUCache(3)
cache.set(1,1)
cache.set(2,2)
cache.set(1,1)
cache.set(3,3)
cache.get(2)