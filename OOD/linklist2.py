class Node:
        def __init__(self,data):
            self.data = data
            self.next = None
            self.previous = None

        def __str__(self):
            return str(self.data)

class LinkedList:
        
    def __init__(self):
        self.head = None
        self.tail = self.head
        self.size = 0
    
    def isEmpty(self):
         return self.head == None
    
    def append(self,data):
        n = Node(data)
        if self.isEmpty():
         self.head = self.tail = n
        else:
            n.previous = self.tail
            self.tail.next = n
            self.tail = n
        

    def __str__(self):
        ans = []
        node = self.head
        while node:
            ans.append(str(node))
            node = node.next
        return '->'.join(ans)
    
    # def compare(self):
    #     cur = self.head
    #     while cur.next:
    #         nxt = cur.next
    #         if nxt.data < cur.data:
    #             l.swap()
    #         cur = cur.next
        #print("hee")
    
    def swap(self):
        end = None
        while end != self.head:
            cur = self.head
            new_next = None
            new_prav = None
            frist = 1
            swapped = False

            while cur and cur.next != end:
                nxt = cur.next
                while nxt.data < cur.data and cur.next:
                    swapped = True
                    #prev_node = cur.previous

                    new_next = cur.next
                    cur.next = new_next.next
                    new_next.next = cur

                    # new_next.previous = prev_node
                    # cur.previous = new_next

                    if frist:
                        if cur.previous:
                            cur.previous.next = new_next
                            frist = 0
                    else:
                        new_prav.next = new_next
                
                    new_prav = new_next
                    print(l)
                #print(l)
                cur = cur.next 
            end = cur
            if swapped ==False:
                break
    
l = LinkedList()

inp = list(map(int,input("Enter Input: ").split(",")))
for item in inp :
    l.append(item)
l.swap()