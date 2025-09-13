class Queue:
    def __init__(self, init_list = []):
        self.list = init_list
    
    def enqueue(self,data):
        self.list.append(data)
        

    def dequeue(self):
        return self.list.pop(0) if not self.is_empty() else None
    
    def is_empty(self):
        return len(self.list) == 0
        
        
    def peek(self):
        return self.list[0] 
    
    def last(self):
        return self.list[-1] if not self.is_empty() else None
        
        
    
    @property
    def size(self):
        return len(self.list)
    
    def __str__(self):
        return str(self.list)
    
q = Queue()

print("*****Hot Potato Game*****")
inp,num = input("Enter Input: ").split("/")
num = int(num)
name = list(map(str, inp.split(",")))

for item in name:
    q.enqueue(item)

name = []


while q.size > 1:
    frist = q.peek()
    print(f"{frist} is the first player holding the potato")
    for i in range(num):
        zero = q.dequeue()
        frist = q.peek()
        print(f"  Potato passed to: {frist}")
        #name.append(q.dequeue())
        q.enqueue(zero)
    #last = q.last()
    q.dequeue()
    print(f"Eliminated: {frist}. Remaining players: {q.list}")

print()
print(f"The winner is: {q.peek()}!")