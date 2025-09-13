class Queue:
    def __init__(self):
        self.items = []
    
    def enQueue(self,i):
        self.items.append(i)

    def is_empty(self):
        return len(self.items) == 0

    def deQueue(self):
        return self.items.pop(0) if not self.is_empty() else None

    def peek(self):
        return self.items[-1] if not self.is_empty() else None

q1 = Queue()
q2 = Queue()
q3 = Queue()
q4 = Queue()

print(" ***Queue of Queue of Queue of ...*** ")
inp = input("Enter Input : ").split(",")

for item in inp:
    if item.startswith("en"):
        value = item[3:]
        # q1.enQueue(value)
        x = item[3]
        if q1.items == []:
            q = Queue()
            q.enQueue(value)
            print(f"Enqueued: {value}")
            q1.enQueue(q)
        else:
            temp = True
            for item2 in q1.items:
                if item2.items[0][0] == x:
                    item2.enQueue(value)
                    print(f"Enqueued: {value}")

                    temp =False
            if temp:
                q = Queue()
                q.enQueue(value)
                q1.enQueue(q) 
                print(f"Enqueued: {value}")
  
        print(f"Queue state: {[[int(i) for i in j.items ] for j in q1.items]}")
    if item.startswith("de"): 
        if q1.is_empty():   
            print("Queue is empty")
            continue
        j = q1.items[0].deQueue()
        print(f"Dequeued: {j}")    
        if q1.items[0].is_empty():  
            q1.deQueue()
        #print(f"Dequeued: {j}")    
 
        print(f"Queue state: {[[int(i) for i in j.items ] for j in q1.items]}")





