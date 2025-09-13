class Node:
    def __init__(self, name, type):  
        self.name = name
        self.type = type
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, name, type):
        new_node = Node(name, type)
        if not self.head:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def remove_first_by_type(self, type):
        prev = None
        cur = self.head
        while cur:
            if cur.type == type:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                return cur.name
            prev = cur
            cur = cur.next
        return None  

    def pop_for_task(self, total_unit, type_priority, unit_dict):
        used = []
        for t in type_priority:
            while total_unit > 0:
                ant_name = self.remove_first_by_type(t)
                if not ant_name:
                    break
                used.append(ant_name)
                total_unit -= unit_dict[t]
        return used, total_unit <= 0  

    def get_remaining_by_type(self, type):
        cur = self.head
        result = []
        while cur:
            if cur.type == type:
                result.append(cur.name)
            cur = cur.next
        return result

    def is_empty_by_type(self, type):
        cur = self.head
        while cur:
            if cur.type == type:
                return False
            cur = cur.next
        return True

    def __str__(self):
        result = []
        cur = self.head
        while cur:
            result.append(cur.name)
            cur = cur.next
        return ' '.join(result) if result else "Empty"


print("***This colony is our home***")
inp = input("Enter input : ").split("/")
init_ants = inp[0].split()
commands = inp[1].split(",")

num_worker = int(init_ants[0])
num_army = int(init_ants[1])


carry_unit = {'W': 2, 'A': 5}
fight_unit = {'A': 10, 'W': 5}

ant_list = LinkedList()


w_count = 0
a_count = 0
for i in range(num_worker):
    w_count += 1
    ant_list.append(f"W{w_count}", 'W')
for i in range(num_army):
    a_count += 1
    ant_list.append(f"A{a_count}", 'A')

print("Current Ant List:", ant_list)
print()
angry = 0
colony_broken = False

for command in commands:
    if colony_broken:
        break

    parts = command.strip().split()

    if parts[0] == 'C':
        food = int(parts[1])
        print(f"Food carrying mission :", end=' ')
        used, success = ant_list.pop_for_task(food, ['W', 'A'], carry_unit)
        print(' '.join(used) if used else "Empty")
        if not success:
            angry += 1
            if angry < 3:
                print("The food load is incomplete!")
                print("Queen is angry! ! !")
        if angry == 3:
            print("The food load is incomplete!")
            print("Queen is angry! ! !")
            print("**The queen is furious! The ant colony has been destroyed**")
            colony_broken = True

    elif parts[0] == 'F':
        hp = int(parts[1])
        print(f"Attack mission :", end=' ')
        used, success = ant_list.pop_for_task(hp, ['A', 'W'], fight_unit)
        print(' '.join(used) if used else "None")
        if not success:
            print("Ant nest has fallen!")
            colony_broken = True

    elif parts[0] == 'S':
        w_remain = ant_list.get_remaining_by_type('W')
        a_remain = ant_list.get_remaining_by_type('A')
        print("-> Remaining worker ants:", ' '.join(w_remain) if w_remain else "Empty")
        print("-> Remaining soldier ants:", ' '.join(a_remain) if a_remain else "Empty")

    elif parts[0] == 'W':
        amount = int(parts[1])
        # ไม่มีมดงานเหลืออยู่ เริ่มนับใหม่
        if ant_list.is_empty_by_type('W'):
            w_count = 0
        for _ in range(amount):
            w_count += 1
            ant_list.append(f"W{w_count}", 'W')

    elif parts[0] == 'A':
        amount = int(parts[1])
        if ant_list.is_empty_by_type('A'):
            a_count = 0
        for _ in range(amount):
            a_count += 1
            ant_list.append(f"A{a_count}", 'A')
