class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        tail = self.head
        while tail.next:
            tail = tail.next
        tail.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" → " if current.next else "\n")
            current = current.next

    def swap_k(self,k):
        #head = self.head
        self.head = self._swap_k(self.head, k, flag=True)
        #self.print_list()

    def _swap_k(self,head,k,flag):
        if head == None:
            return None

        cur = head
        newnext =None
        newprev = None
        count = 0
        if flag:
            while cur and count < k:
                newnext = cur.next
                cur.next = newprev
                newprev = cur
                cur = newnext
                count += 1
            head.next = self._swap_k(cur, k, not flag)
            return newprev
        else:
            while cur and count < k:
                newprev = cur
                cur = cur.next
                count += 1
            newprev.next = self._swap_k(cur, k, not flag)
            return head


l = LinkedList()
inp,num = input("Input : ").split(",")
k= int(num)
lalist = list(inp.split())
for item in lalist:
    l.append(item)

print(l.print_list())
if k > 0:
    l.swap_k(k)

print(l.print_list())
