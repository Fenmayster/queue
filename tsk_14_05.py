import sys

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def push(self, n):
        new_node = Node(n)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.count += 1
        return "ok"

    def pop(self):
        if self.head is None:
            return "error"
        
        val = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
            
        self.count -= 1
        return val

    def front(self):
        if self.head is None:
            return "error"
        return self.head.value

    def size(self):
        return self.count

    def clear(self):
        self.head = None
        self.tail = None
        self.count = 0
        return "ok"

def main():
    q = Queue()
    for line in sys.stdin:
        parts = line.split()
        if not parts:
            continue
            
        cmd = parts[0]
        
        if cmd == "push":
            print(q.push(int(parts[1])))
        elif cmd == "pop":
            print(q.pop())
        elif cmd == "front":
            print(q.front())
        elif cmd == "size":
            print(q.size())
        elif cmd == "clear":
            print(q.clear())
        elif cmd == "exit":
            print("bye")
            break

if __name__ == "__main__":
    main()