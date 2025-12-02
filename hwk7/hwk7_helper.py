# Name:  - Rey Snyder <br>
# Peers:  - names of CSC252 students who you consulted or ``N/A'' <br>
# References:  - URL of resources used <br>
from hwk7 import *

def getSmallTree() -> BTNode:
    root = BTNode(10)
    root.left = BTNode(34)
    root.right = BTNode(89)
    root.left.left = BTNode(45)
    root.left.right = BTNode(50)
    return root

def getOrderedTree() -> BTNode:
    root = BTNode(10)
    root.left = BTNode(5)
    root.right = BTNode(20)
    root.left.left = BTNode(2)
    root.left.right = BTNode(8)
    return root

def leftTree() -> BTNode:
    root = BTNode(10)
    root.left = BTNode(9)
    root.left.left = BTNode(8)
    root.left.left.left = BTNode(7)
    root.left.left.left.left = BTNode(6)
    root.left.left.left.left.left = BTNode(5)
    return root

def rightTree() -> BTNode:
    root = BTNode(1)
    root.right = BTNode(2)
    root.right.right = BTNode(3)
    root.right.right.right = BTNode(4)
    root.right.right.right.right = BTNode(5)
    root.right.right.right.right.right = BTNode(6)
    return root

def BST() -> BTNode:
    root = BTNode(40)
    root.left = BTNode(20)
    root.right = BTNode(60)
    root.left.left = BTNode(10)
    root.left.right = BTNode(30)
    root.right.left = BTNode(50)
    root.right.right = BTNode(70)
    return root

def main():
    one_node = BTNode(10)
    empty_tree = BTNode(None)
    trees = [getSmallTree(), getOrderedTree(), leftTree(), rightTree(), BST(), one_node, empty_tree, None]

    print("_____________________")
    print("\nProblem 1 (Traversal):")
    print("_____________________")
    for i in range(len(trees)):
        print(f"Test {i + 1}:")
        print(inOrderWalk(trees[i]))
        print("_____________________")
    print("\nProblem 2 (LT2BST): NOTE: since I didn't finish the printTree problem, I verfied that my trees" \
    "were correct by setting  a breakpoint using the debugger and looking at the tree after each call.")
    print("_____________________")
    for i in range(len(trees)):
        print(f"Test {i + 19}:")
        t = listToTree(merge_sort((inOrderWalk(trees[i]))))
        print(inOrderWalk(t))
        print("_____________________")
    print("\nProblem 3 (BT2BST):")
    for i in range(len(trees)):
        print(f"Test {i + 17}:")
        t = fixTree(trees[i])
        print(inOrderWalk(t))
        print("_____________________")
    print("\nProblem 4 (addNodeBST):")
    print("_____________________")
    for i, t in enumerate(trees):
        print(f"Test {i + 26}")
        tree_copy = fixTree(t)
        print(addNodeBST(tree_copy, 15))
        print(inOrderWalk(tree_copy))
        print("_____________________")
    print("\nProblem 5 (removeNodeBST):")
    print("_____________________")
    for i, t in enumerate(trees):
        print(f"Test {i + 35}:")
        tree_copy = fixTree(t) 
        print(removeNodeBST(tree_copy, 10))
        print(inOrderWalk(tree_copy))
        print("_____________________")
    print("\nProblem 6 (isBalance):")
    for i, t in enumerate(trees):
        print(f"Test {i + 41}: Is balanced?")
        print(isBalanced(t))
        print(inOrderWalk(t))
        print("_____________________")
    
if __name__ == "__main__":
    main()