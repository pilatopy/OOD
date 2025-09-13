class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.previous = None
class Linklist:
    def __init__(self,head = None):
        if head == None:
            self.head = self.tail =None
            self.size = 0
        else:
            self.head = head
            t = self.head
            self.size = 1
            while t.next != None:
                self.size += 1
                t = t.next
            self.tail = t

    def __str__(self):
        if self.isEmpty():
            return "Empty"
        cur, s = self.head, str(self.head.value) + " "
        while cur.next != None:
            s += str(cur.next.value) + " "
            cur = cur.next
        return s
    
    def __len__(self):
        return self.size

    def isEmpty(self):
        return self.head == None

    def append(self, data):
        n = Node(data)
        if self.isEmpty():
            self.head = self.tail = n
        else:
            n.previous = self.tail
            self.tail.next = n
            self.tail = n

    def compare(self,list2):
        if len(self) != len(list2):
            return False
        else:
            p = self.head
            selfdata = []
            selfcount = []
            while p != None:
                if p.data not in selfdata:
                    selfdata.append(p.data)
                    selfcount.append(1)
                    
                else:
                    for idex in range(len(selfdata)):
                        if selfdata[idex] == p.data:
                            selfcount[idex] += 1
                            break
                p = p.next

            p = list2.head
            while p != None:
                if p.data not in selfdata:
                    return False
                else:
                    for idex in range(len(selfdata)):
                        if selfdata[idex] == p.data:
                            if selfcount[idex] >0:
                                selfcount[idex] -= 1
                            break
                p = p.next
            return True if all(count == 0 for count in selfcount) else False


l1 = Linklist()
l2 = Linklist()
list1,list2 = input("List1,List2 : ").split(",")
list1 = list1.split()
list2 = list2.split()
for item in list1:
    l1.append(item)
for item in list2:
    l2.append(item)
#print(l2)
print(l1.compare(l2))