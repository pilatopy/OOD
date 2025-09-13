class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
    def __str__(self):
        return str(self.data)

class BST:
    def __init__(self):
        self.root = None
        self.foundtreasure = False

    def insert(self, data):
        self.root = BST._insert(self.root,data)
        return self.root
    def _insert(root,data):
        if root is None:
            return Node(data)
        
        else:
            if data < root.data:
                root.left = BST._insert(root.left,data)
            elif data >root.data:
                root.right = BST._insert(root.right,data)
            return root
        
    def chenk(self,node,exit,treasure,listkeep):
        if node is  None:
            return False
        # if node.left is None and node.right is None:
        #     return node.data
        #print(target)
        
        if node.data == treasure:
            self.foundtreasure = True
            print("Found Treasure !!!")
           
        if node.data == exit and self.foundtreasure == True:
            listkeep.append(node.data)
            return True
        
        listkeep.append(node.data)
        print("❌", " -> ".join(map(str, listkeep)))

        if self.chenk(node.left,exit,treasure,listkeep) or self.chenk(node.right,exit,treasure,listkeep):
            return True
        # if self.chenk(node.right,target,listkeep):
        #     listkeep.append(node.data)
        #     return True
        # if self.chenk(node.left,target,listkeep) :
        #     listkeep.append(node.data)
        #     return True
        # return False
        listkeep.pop()
        return False
    # def inorder(self,node,listkeep):
    #     if node:
    #         self.inorder(node.left,listkeep)
    #         listkeep

    def printTree(self, node, level = 0):
        if node != None:
            self.printTree(node.right, level + 1)
            print('     ' * level, node)
            self.printTree(node.left, level + 1)

T = BST()
inp,treasure,exit = input("Enter Input : ").split("/")
treasure = int(treasure)
exit = int(exit)
#print(exit)
inp = [int(i) for i in inp.split()]
for i in inp:
    root = T.insert(i)
T.printTree(root)
print("-------------------------------------------------")
listkeep = []
found = T.chenk(T.root,exit,treasure,listkeep)
if found :
    print("Found Escape !!!")
    print("✅", " -> ".join(map(str, listkeep)))
    print(">>> Mission Complete <<<")
else:
    print(">>> Mission Failed <<<")
#print(listkeep)