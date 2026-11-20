class ListNode:
    def __init__(self, key=0, val=0, next_node=None, prev_node=None):
        self.val = val
        self.key = key
        self.next_node = next_node
        self.prev_node = prev_node

class LRUCache:

    def __init__(self, capacity: int):

        self.key_val_store = {}
        self.capacity = capacity
        self.left_dummy = ListNode()
        self.right_dummy = ListNode()
        self.left_dummy.next_node = self.right_dummy
        self.right_dummy.prev_node = self.left_dummy
    
    def insert(self, node):
        temp = self.right_dummy.prev_node
        self.right_dummy.prev_node = node
        temp.next_node = node

        node.next_node = self.right_dummy
        node.prev_node = temp

    def remove(self, node):
        prev, nxt = node.prev_node, node.next_node
        prev.next_node = nxt
        nxt.prev_node = prev


    def get(self, key: int) -> int:
        if key not in self.key_val_store:
            return -1
        #there is a hit to the cache
        node = self.key_val_store[key]
        self.remove(node)
        self.insert(node)
        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.key_val_store:
            node = self.key_val_store[key]
            node.val = value
            self.remove(node)
            self.insert(node)
        else:
            new_node = ListNode(key, value)
            self.insert(new_node)
            self.key_val_store[key] = new_node
            if len(self.key_val_store) > self.capacity:
                lru = self.left_dummy.next_node
                self.remove(lru)
                del self.key_val_store[lru.key]


           




        
