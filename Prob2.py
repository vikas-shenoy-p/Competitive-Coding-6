# Method 1 - Hashmap: message -> the last time it printed
# TC - O(1) per call
# SC - O(U): U = number of unique messages ever seen (the map never removes anything)
class Logger:
    def __init__(self):
        self.m = {}   # message -> timestamp when it last printed

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message in self.m:
            if timestamp < self.m[message] + 10:   # printed less than 10 seconds ago, so block it
                return False
        self.m[message] = timestamp                # it prints, so record this time
        return True
        
# Method 2 - DLL + Hashmap: a sliding 10-second window - LRU Cache method
# The DLL holds only messages printed in the last 10 seconds, oldest at the head and newest at the tail.
# Timestamps never decrease, so the list stays sorted by time and expired messages are always at the head.
# The map gives an O(1) "is this message in the window?" check.
# TC - O(1) amortized per call: each node is added once and removed once
#      (a single call can be O(k) if k messages expire at once)
# SC - O(k): k = number of messages printed in the last 10 seconds, so memory doesn't keep growing over time

class Node:
    def __init__(self, ts, msg):
        self.ts = ts          # the time this message printed
        self.msg = msg        # the message text (needed to delete it from the map when it expires)
        self.next = None
        self.prev = None

class Logger:

    def __init__(self):
        self.m = {}                    # message -> its node in the DLL
        self.head = Node(-1, "")       # dummy head (oldest side)
        self.tail = Node(-1, "")       # dummy tail (newest side)
        self.head.next = self.tail
        self.tail.prev = self.head

    def delete(self, node):            # unlink a node in O(1)
        node.prev.next = node.next
        node.next.prev = node.prev

    def add(self, node):               # add a node at the tail (newest end)
        node.prev = self.tail.prev
        node.next = self.tail
        node.prev.next = node
        node.next.prev = node

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        # 1. Remove expired messages from the head (printed 10 or more seconds ago)
        while self.head.next != self.tail and self.head.next.ts <= timestamp - 10:
            del self.m[self.head.next.msg]     # remove from the map first, while head.next still points to it
            self.delete(self.head.next)

        # 2. Still in the window, so it printed less than 10 seconds ago: block it
        if message in self.m:
            return False

        # 3. New or expired message: it prints, so add it as the newest entry
        new_node = Node(timestamp, message)
        self.m[message] = new_node
        self.add(new_node)
        return True
