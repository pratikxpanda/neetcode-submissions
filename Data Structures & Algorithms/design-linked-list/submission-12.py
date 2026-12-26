class Node:
    def __init__(self, val: int):
        self.val = val
        self.prev = None
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = Node(0)
        self.tail = Node(0)

        self.head.next = self.tail
        self.tail.prev = self.head

        self.size = 0
    
    def _getNode(self, index: int) -> Node:
        curr_node = self.head.next

        for _ in range(index):
            curr_node = curr_node.next
        
        return curr_node

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        return self._getNode(index).val
    
    def _insertNode(self, prev_node: Node, next_node: Node, val: int) -> None:
        new_node = Node(val)
        new_node.prev = prev_node
        new_node.next = next_node

        prev_node.next = new_node
        next_node.prev = new_node

        self.size += 1

    def addAtHead(self, val: int) -> None:
        self._insertNode(self.head, self.head.next, val)

    def addAtTail(self, val: int) -> None:
        self._insertNode(self.tail.prev, self.tail, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0:
            index = 0
        
        if index > self.size:
            return
        
        if index == self.size:
            self.addAtTail(val)
        else:
            next_node = self._getNode(index)
            self._insertNode(next_node.prev, next_node, val)
    
    def _deleteNode(self, node: Node) -> None:
        node.next.prev = node.prev
        node.prev.next = node.next

        self.size -= 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        self._deleteNode(self._getNode(index))


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)