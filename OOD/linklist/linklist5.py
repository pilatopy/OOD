class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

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

    def swap_k_alternate(self,k):
        self.head = self._swap_k_alternate(self.head,k,True)
        self.print_list()
    
    def _swap_k_alternate(self,head,k,reverse_flag):
        if head == None:
            return None
        
        cur = head
        count = 0
        new_next = None
        new_prev = None
    
        if reverse_flag:
            while cur and count<k:
                new_next = cur.next
                cur.next = new_prev
                new_prev = cur
                cur = new_next
                count += 1
                #print(self.head.data)
            head.next = self._swap_k_alternate(cur,k, not reverse_flag)
            return(new_prev)
        else:
            #current = cur
            cur = head
            count = 0
            #self.head.next = current
            while cur and count < k:
                # new_next = cur.next
                new_prev = cur
                cur = cur.next
                count += 1
            new_prev.next = self._swap_k_alternate(cur,k, not reverse_flag)
            return (head)

        # while cur.next:
        #     new_next = cur.next
        #     cur.next = new_next.next
        #     new_next.next = cur

        #     if new_prev:
        #         new_prev.next = new_next
        #     else:
        #         self.head = new_next

        #     new_prev = new_next

        #     #cur = cur.next


    # def reverse(self):
    #     cur = self.head
    #     while cur:

        
        

l= LinkedList()
inp1,k = input("Input : ").split(",")
k =int(k)
inp1 = list(map(int,inp1.split()))
#print(inp1)
# for i in range(len(inp1)-1):
#     if i < k:
#         l.append(inp1[i])
for item in inp1:
    l.append(item)
l.swap_k_alternate(k)
#print(l.print_list())