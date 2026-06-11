import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class List:
    def __init__(self):
        self.head = None
        self.tail = None

    def addToTail(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def Print(self):
        curr = self.head
        while curr is not None:
            print(curr.data, end=" ")
            curr = curr.next
        print()

    def PrintReverse(self):
        self._print_reverse_recursive(self.head)
        print()
    def _print_reverse_recursive(self, node):
        if node is None:
            return
        self._print_reverse_recursive(node.next)
        print(node.data, end=" ")

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return     
    n = int(input_data[0])
    my_list = List()
    for i in range(1, n + 1):
        my_list.addToTail(int(input_data[i]))
