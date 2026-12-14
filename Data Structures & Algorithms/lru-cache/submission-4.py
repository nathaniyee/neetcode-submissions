class Node:
    
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # key -> Node

        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert_front(self, node):
        first = self.head.next

        node.next = first
        node.prev = self.head
        self.head.next = node
        first.prev = node


    def get(self, key: int) -> int:
        # cache hit
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert_front(node)
            return node.value
        # cache miss: return -1, no eviction needed
        return -1
        

    def put(self, key: int, value: int) -> None:
        # update the value of the key if the key exists
        # case 1: key exists
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.remove(node)
            self.insert_front(node)
        # case 2: key does NOT exist, add key-value pair to cache -> could cause an eviction
        else:
            node = Node(key, value)
            self.cache[key] = node
            self.insert_front(node)
            # eviction
            if len(self.cache) > self.capacity:
                lru = self.tail.prev
                self.remove(lru)
                del self.cache[lru.key]
        
