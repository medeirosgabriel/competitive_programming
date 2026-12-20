class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.freq = 1
        self.prev = None
        self.next = None

class  DoublyLinkedList:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    
    def add(self, node):
        prev, next = self.tail.prev, self.tail
        prev.next = next.prev = node
        node.prev = prev
        node.next = next
        self.size += 1

    def remove(self, node):
        prev_node, next_node = node.prev, node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        self.size -= 1
    
    def remove_lru(self):
        if self.size == 0: return None
        node = self.head.next
        self.remove(node)
        return node

class LFUCache(object):

    def __init__(self, capacity):
        """
        :type capacity: int
        """
        self.cap = capacity
        self.nodes = {}
        self.freq_lists = {}
        self.min_freq = 0

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key not in self.nodes: return -1
        node = self.nodes[key]
        self.update_freq(node)
        return node.value
        

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        if self.cap == 0: return

        if key in self.nodes:
            node = self.nodes[key]
            node.value = value
            self.update_freq(node)
            return node.value

        if len(self.nodes) >= self.cap:
            lfu_list = self.freq_lists[self.min_freq]
            removed = lfu_list.remove_lru()
            del self.nodes[removed.key]
        
        node = Node(key, value)
        self.nodes[key] = node
        if 1 not in self.freq_lists:
            self.freq_lists[1] = DoublyLinkedList()
        self.freq_lists[1].add(node)
        self.min_freq = 1



    def update_freq(self, node):
        freq = node.freq
        current_list = self.freq_lists[freq]
        current_list.remove(node)
        if current_list.size == 0 and freq == self.min_freq:
            self.min_freq += 1
        node.freq += 1
        if (node.freq not in self.freq_lists):
            self.freq_lists[node.freq] = DoublyLinkedList()
        self.freq_lists[node.freq].add(node)
        
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
