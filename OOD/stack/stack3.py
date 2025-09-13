class Stack:
    def __init__(self,list_items=None):
        if list_items == None:
            self.items =[]
        else:
            self.items = list_items
    def is_empty(self):
        return len(self.items)==0

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            return None
        
    def push(self,i):
        self.items.append(i)

    def pop(self):
        return self.items.pop()

s = Stack()

inp1,inp2 = input("Enter Input : ").split("/")
inp1 = inp1.split()
inp2 = inp2.split(",")
start = list(map(int,inp1))
action = list(map(str,inp2))

for item1 in start:
    if item1 != 0:
        s.push(item1)

print()
print("start") 
print(s.items)
print()

dmg=0
for item2 in action:
    if item2[0] == "s":
        # if len(item)==8:
        #     attack = item[-2:]
        # else:
        #     attack = item[-1:]
        
        attack = int(item2[6:])
        s.push(attack)
        print("spawn an enemy of",(attack),"HP")
        print(s.items)
        print()
    else:
        dmg = int(item2[4:])
#print(s.items)

# if dmg != 0:
#     for item in s.items :
#         last_mon = s.peek()
#         dead = dmg - last_mon
#         dmg = dead
#         if dead >= 0 :
#             s.pop()
#             print(dead)
j=0
last = ""

if dmg ==  0:
    last = "Invalid number"
k = dmg
if dmg > 0:
    while dmg > 0 and not s.is_empty():
        last_mon = s.peek()
        #print(dmg,last_mon)
        if dmg >= last_mon:
            destroyed = s.pop()
            dmg = dmg - destroyed
            j = j+1
        else:
            if not s.is_empty():
                s.items[-1] -= dmg
            dmg = 0
            break
if k != 0:
    print("deal",(k),"damage, killed",(j),"enemy")
    print(s.items)
    print()


if s.items == []:
   last = ">>>> Player Wins <<<<"
print(last)