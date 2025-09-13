class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self,data):
        self.items.append(data)
    
    def isEmpty(self):
        return len(self.items)==0
    
    def dequeue(self):
        return self.items.pop(0) if not self.isEmpty() else None
    
def buildTree(inplist):
    if not inplist:
        return None
    
    root = TreeNode(inplist[0])
    q = Queue()
    q.enqueue(root)
    i = 1
    while not q.isEmpty() and i < len(inplist):
        node = q.dequeue()

        if i < len(inplist):
            node.left = TreeNode(inplist[i]) #2 #4
            q.enqueue(node.left) #[2] #[2,3,4]
            i += 1
        if i < len(inplist):
            node.right = TreeNode(inplist[i]) #3 #5
            q.enqueue(node.right) #[2,3] #[2,3,4,5]
            i += 1
    #print(node.left.val)
    return root

def mirror(root,target,currentdeep):
    if not root:
        return None
    if target == 0 or (target > 0 and (currentdeep % target) == (target - 1)):
        #print("boo")
        root.left,root.right = root.right,root.left #must ทำพร้อมกันไม่งั้นจะกลายเป็น(B,B)
        # return
       
    
    mirror(root.left,target,currentdeep+1)
    mirror(root.right,target,currentdeep+1)

def treetolist(root):
    if not root:
        return None
    q = Queue()
    q.enqueue(root)
    res = []
    while not q.isEmpty():
        node =  q.dequeue()
        res.append(node.val)
        if node.left!=None:
            q.enqueue(node.left)
        if node.right!=None:
            q.enqueue(node.right)
    return res


def printTreeVisual(root, indent="", last='updown'):
    if root != None:
        print(indent, end='')
        if last == 'updown': 
            print("Root----", end='')
            indent += "       "
        elif last == 'right': 
            print("R----", end='')
            indent += "       "
        elif last == 'left': 
            print("L----", end='')
            indent += "       "
        print(root.val)
        printTreeVisual(root.left, indent, 'left')
        printTreeVisual(root.right, indent, 'right')

print(" *** Mirror Tree ***")
T = TreeNode() #not use
inp,target = input("Enter nodes in level-order,depth : ").split(",")
target = int(target)
inp = [int(i) for i in inp.split()]
root = buildTree(inp)
print(f"before mirror: {treetolist(root)}")
printTreeVisual(root)
mirror(root,target,currentdeep=0)
print(f"after mirror : {treetolist(root)}")
printTreeVisual(root)