class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def __str__(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.head, str(self.head.data) + " "
        while cur.next:
            s += str(cur.next.data) + " "
            cur = cur.next
        return s
    
    def __len__(self):
        count = 0
        cur = self.head
        while cur:
            count += 1
            cur = cur.next
        return count

    def isEmpty(self):
        return self.head is None
    
    def appand(self,item):
        n = Node(item)
        if self.isEmpty():
            self.head = self.tail = Node(item) 
        else:
            t = self.head
            while t.next:
                t = t.next  
            t.next = n
            n.prev = t
            self.tail = n

    def compare(self, other):
        if len(self) != len(other):
            return False
        else:
            contentlist1 = []
            counterlist1 = []
            p=self.head
            while p:
                # for index in range (len(self)):
                if p.data not in contentlist1:
                    contentlist1.append(p.data)
                    counterlist1.append(1)
                else:
                    for index in range (len(contentlist1)):
                        if contentlist1[index] == p.data:
                            counterlist1[index] += 1
                            break
                p = p.next

            p=other.head
            #print(p)
            while p:
                if p.data not in contentlist1:
                    return "False"
                else:
                    index = contentlist1.index(p.data)
                    if contentlist1[index] == p.data:
                        if counterlist1[index] >0:
                            counterlist1[index] -= 1
                p = p.next
            return "True" if all(count == 0 for count in counterlist1) else "False"

l1 = LinkedList()
l2 = LinkedList()
inp,inp2 = input("List1,List2 : ").split(",")
list1 = list(inp.split())
list2 = list(inp2.split())
for item in list1:
    l1.appand(item)
for item in list2:
    l2.appand(item)
#print(l2)

print(l1.compare(l2))