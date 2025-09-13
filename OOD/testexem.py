class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def __str__(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.head, str(self.head.value) + " "
        while cur.next != None:
            s += str(cur.next.value) + " "
            cur = cur.next
        return s

    def reverse(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.tail, str(self.tail.value) + " "
        while cur.previous != None:
            s += str(cur.previous.value) + " "
            cur = cur.previous
        return s

    def isEmpty(self):
        return self.head == None

    def append(self, item):
        n = Node(item)
        if self.isEmpty(): 
            self.head = self.tail = n
        else:
            n.previous = self.tail
            self.tail.next = n
            self.tail = n
        #Code Here

    def addHead(self, item):
        #Code Here
        n = Node(item)
        if self.isEmpty():
            self.head = self.tail = n
        else:
            n.next = self.head
            self.head.previous = n
            self.head = n

    # def insert(self, pos, item):
    #     n = Node(item)
    #     count = 0
    #     cur = self.head
    #     while cur.next != None:
    #         cur = cur.next
    #         if count == pos:
    #             n.next = cur
    #             n.previous = cur.previous
    #             if cur.previous:
    #                 cur.previous.next = n
    #             cur.previous = n
    #             if cur == self.head:
    #                 self.head = n
    #         count += 1

    def size(self):
        #Code Here
        count = 0
        cur = self.head
        while cur:
            count += 1
            cur = cur.next
        return count
    
    def insert(self, pos, item):
        n = Node(item)
        if pos <= 0:
            if self.isEmpty():
                self.head = self.tail = n
            else:
                n.next = self.head
                self.head.previous = n
                self.head = n
        elif pos == self.size():
            self.append(item)
        else:
            count = 0
            cur = self.head
            while cur :
                if count == pos - 1:
                    n.next = cur.next
                    n.previous = cur
                    if cur.next:
                        cur.next.previous = n
                    cur.next = n
                    return
                cur = cur.next
                count += 1

    def search(self, item):
        cur = self.head
        while cur:
            if cur.value == item:
                return "Found"
            cur = cur.next
        return "Not Found"
        #Code Here

    def index(self, item):
        cur = self.head
        index = 0
        while cur :
            if cur.value == item:
                return index
            index += 1
            cur = cur.next
        return -1  # If item not found
        #Code Here


    def pop(self, pos):
        cur = self.head
        index = 0
        if self.isEmpty():
            return "Empty"
        if pos < 0 or pos >= self.size():
            return "Index out of range"
        if pos == 0:
            if self.head == self.tail:
                self.head = self.tail = None
                return "Success"
            else:
                self.head = self.head.next
                self.head.previous = None
                return "Success"
        while cur and index < pos:
            cur = cur.next
            index += 1
        cur.next.previous = cur.previous
        if cur.previous:
            cur.previous.next = cur.next
        #Code Here

L = LinkedList()
inp = input('Enter Input : ').split(',')
for i in inp:
    if i[:2] == "AP":
        L.append(i[3:])
    elif i[:2] == "AH":
        L.addHead(i[3:])
    elif i[:2] == "SE":
        print("{0} {1} in {2}".format(L.search(i[3:]), i[3:], L))
    elif i[:2] == "SI":
        print("Linked List size = {0} : {1}".format(L.size(), L))
    elif i[:2] == "ID":
        print("Index ({0}) = {1} : {2}".format(i[3:], L.index(i[3:]), L))
    elif i[:2] == "PO":
        before = "{}".format(L)
        k = L.pop(int(i[3:]))
        print(("{0} | {1}-> {2}".format(k, before, L)) if k == "Success" else ("{0} | {1}".format(k, L)))
    elif i[:2] == "IS":
        data = i[3:].split()
        L.insert(int(data[0]), data[1])
print("Linked List :", L)
print("Linked List Reverse :", L.reverse())