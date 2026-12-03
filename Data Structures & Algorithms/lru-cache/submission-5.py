class LRUCache:

    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.size = capacity

    def get(self, key: int) -> int: # O(1)
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache.get(key)

    def put(self, key: int, value: int) -> None: # O(1)
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.size:
            self.cache.popitem(last=False)



