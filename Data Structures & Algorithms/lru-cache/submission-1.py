class Node: 
    def __init__(self, key , value): 
        self.key, self.value =  key, value
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} 
        self.least, self.most = Node(0, 0), Node(0, 0)
        self.least.next = self.most
        self.most.prev  = self.least

    def remove(self, node): 
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev

    def insert(self, node): 
        leftOfMost = self.most.prev

        leftOfMost.next = node

        self.most.prev = node
        node.prev = leftOfMost
        node.next = self.most

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap: 
            lru = self.least.next
            del self.cache[lru.key]
            self.remove(lru)



