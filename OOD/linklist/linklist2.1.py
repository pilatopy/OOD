class LinkedList:
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None

        def __str__(self):
            return str(self.data)

    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        new_node = self.Node(data)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def __str__(self):
        current = self.head
        result = []
        while current:
            result.append(str(current))
            current = current.next
        return '->'.join(result)

    def bubble_sort(self):
        if not self.head or not self.head.next:
            return

        changed = True
        end = True
        while changed:
            changed = False
            prev = None
            current = self.head

            while current and current.next:
                nxt = current.next
                if current.data > nxt.data:
                    print(f"\nSwapping {current.data} and {nxt.data}")
                    changed = True
                    # Swap
                    if prev:
                        prev.next = nxt
                    else:
                        self.head = nxt
                    current.next = nxt.next
                    nxt.next = current
                    prev = nxt
                    print(f"List: {self}")
                    #print()
                else:
                    prev = current
                    current = current.next
        end = False
        print("_______________________________________")

# Main
print("*****Bubble Sort Linked List*****")
inp = input("Enter Input: ").strip()
nums = list(map(int, inp.split(',')))

ll = LinkedList()
for n in nums:
    ll.append(n)

print("Input List:", ll)
print("_______________________________________")
ll.bubble_sort()
#print("_______________________________________")
print("Sorted List:", ll)
