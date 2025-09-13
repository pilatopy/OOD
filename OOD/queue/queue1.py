class Queue:
    def __init__(self):
        self.items = []

    def enQueue(self,i):
        self.items.append(i)

    def is_empty(self):
        return len(self.items) == 0
    
    def deQueue(self):
        # if not self.is_empty():
        #     return self.items.pop(0)
        # else:
        #     return None 
        return self.items.pop(0)
    
q = Queue()

inp = input("Enter Input : ").split(",")
x = list(map(str,inp))
#print(x)

for item in x:
    if item.startswith("E"):
        value = item[2:]
        q.enQueue(value)
        print(f"Add {value} index is {len(q.items)-1}")
    elif item.startswith("D"):
        if not q.is_empty():
            deQ = q.deQueue()
            print(f"Pop {deQ} size in queue is {len(q.items)}")
        else:
            print("-1")

if not q.is_empty():
    print(f"Number in Queue is :  {q.items}")
else:
    print("Empty")
    