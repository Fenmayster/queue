import sys

class Node:
    def __init__(self, data: int):
        self.data = data
        self.next = None

class List:
    def __init__(self):
        self.head = None
        self.tail = None

    def addToTail(self, val: int) -> None:
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def ReorderList(self) -> None:
        if self.head is None or self.head.next is None or self.head.next.next is None:
            return

        slow = self.head
        fast = self.head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        curr = slow.next
        slow.next = None
        prev = None

        while curr:
            next_temp = curr.next
            curr.next = prev
            prev = curr
            curr = next_temp

        first = self.head
        second = prev 

        while second:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2

    def Print(self) -> None:
        curr = self.head
        while curr:
            print(curr.data, end=" ")
            curr = curr.next
        print()


def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    my_list = List()
    for i in range(1, n + 1):
        my_list.addToTail(int(input_data[i]))
    my_list.ReorderList()
    my_list.Print()


if __name__ == "__main__":
    main()