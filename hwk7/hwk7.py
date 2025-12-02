# Name:  - Rey Snyder <br>
# Peers:  - N/A <br>
# References:  - N/A <br>

from collections import deque # type: ignore

#### DO NOT EDIT - START ####
def POL_helper():
    print("File Imported")

class BTNode:
    def __init__(self, data:int):
        self.left:BTNode|None = None
        self.right:BTNode|None = None
        self.data:int = data
#### DO NOT EDIT - END ####

def combine(A:list, B:list) -> list:
    """ Combines 2 arrays into one array (appends the second to the first).

        :param A: (list) First array
        :param B: (list) Second array
        :return: (list) A new array (B is appended to A)

        >>> A = [1, 2, 3]
        >>> B = [4, 5, 6]
        >>> combine(A, B)
        [1, 2, 3, 4, 5, 6]
    """
    if A is None: A = []
    if B is None: B = []
    countA = 0
    for i in range(len(A)):
        if A[i] is not None:
            countA += 1

    countB = 0
    for i in range(len(B)):
        if B[i] is not None:
            countB += 1

    C = [0] * (countA + countB)
    index = 0 
       
    for i in range(len(A)):
        if A[i] is not None:
            C[index] = A[i] 
            index += 1
    for i in range(len(B)):
        if B[i] is not None:
            C[index] = B[i]
            index+=1
    return C

def split(listTree:list, start:int, end:int):
    """ Creates a sub-array of a given array from indices [start, end).

        :param listTree: (list) Array to split
        :param start: (int) Starting index (included in final)
        :param end: (int) Ending index (excluded from final)
        :return: (list) A new array (indices  [start, end))

        >>> A = [1, 2, 3, 4, 5, 6]
        >>> split(A, 1, 5)
        [2, 3, 4, 5]
    """
    not_none = 0
    for i in range(start, end): 
        if listTree[i] is not None: not_none += 1
    A = [0] * not_none
    j = 0
    for i in range(start, end):
        if listTree[i] is not None:
            A[j] = listTree[i]
            j += 1
    return A

# Part 1: Traversal    
def inOrderWalk(root:BTNode|None) -> list[int]|None:
    """ Traverses a given tree in order (left, node, right) and returns 
        the  elements in the tree in list form.

        :param root: (BTNode) Root node of graph
        :return: (list[int]|None) List of in order traversal of graph 

        >>> root = BTNode(10)
        >>> root.left = BTNode(34)
        >>> root.right = BTNode(89)
        >>> inOrderWalk(root)
        [34, 10, 89]
    """
    if root is None:
        return []
    if root.left is None and root.right is None:
        return [root.data]
    left = inOrderWalk(root.left)
    right = inOrderWalk(root.right)
    mid = [root.data]
    ans = combine(left, mid)
    ans = combine(ans, right)
    return ans
    
# Part 2: LT2BST    
def listToTree(tree_as_list:list[int]) -> BTNode|None:
    """ Converts a sorted array to a BST with minimal height.

        :param tree_as_list: (list[int]) List to convert
        :return: (BTNode|None) Root of BST (or None of BST could not be created)

        >>> l = [20, 30, 40, 50, 60, 70, 80]
        >>> listToTree(l)
        #     50
        #   30   70
        # 20 40  60 80
    """
    if tree_as_list is None or len(tree_as_list) == 0:
        return None
    if len(tree_as_list) == 1:
        return BTNode(tree_as_list[0])
    mid_i = len(tree_as_list)//2
    mid = BTNode(tree_as_list[mid_i])
    mid.left = listToTree(split(tree_as_list, 0, mid_i))
    mid.right = listToTree(split(tree_as_list, mid_i + 1, len(tree_as_list)))
    return mid

# Part 3: BT2BST
def merge(arr1: list, arr2: list) -> list:
  """ Merges two sorted lists.
    :param arr1: (list) Sorted list #1
    :param arr2: (list) Sorted list #2
    :return: (list) Merged sorted list

    >>> merge([1, 3], [2, 4])
    [1, 2, 3, 4]
    """
  index1 = 0
  index2 = 0
  merge_index = 0
  merged = [None] * (len(arr1) + len(arr2))
  while index1 < len(arr1) and index2 < len(arr2):
    if arr1[index1] <= arr2[index2]:
      merged[merge_index] = (arr1[index1])      
      index1 += 1
    else:
      merged[merge_index] = (arr2[index2])
      index2 += 1
    merge_index += 1

  while index1 < len(arr1):
    merged[merge_index] = arr1[index1]
    index1 += 1
    merge_index += 1

  while index2 < len(arr2):
    merged[merge_index] = arr2[index2]
    index2 += 1
    merge_index += 1

  return merged

def merge_sort(arr: list) -> list:
    """ Sorts a list (merge_sort algorithm).
    :param arr: (list) List to sort
    :return: (list) sorted list

    >>> merge_sort([1, 3, 2, 4])
    [1, 2, 3, 4]
    """
    n = len(arr)
    if n < 2:
        return arr

    mid = n // 2
    left = split(arr, 0, mid)
    right = split(arr, mid, n)

    left = merge_sort(left)
    right = merge_sort(right)
    return merge(left, right)

def fixTree(root:BTNode|None) -> BTNode|None:
    """ Converts a tree to a valid BST.

        :param root: (BTNode) Root of tree to convert
        :return: (BTNode|None) Valid BST (or None if not possible)

        >>> root = BTNode(10)
        >>> root.left = BTNode(34)
        >>> root.right = BTNode(-40)
        >>> fixTree(root)
        #     50
        #   30   70
        # 20 40  60 80
    """
    l = inOrderWalk(root)
    l = merge_sort(l)
    return listToTree(l)

# Part 4: addNodeBST
def addNodeBST(root:BTNode|None, data:int) -> bool:
    """Adds a new node to a BST.

    :param root: (BTNode|None) Root of the BST
    :param data: (int) Data to insert
    :return: (bool) True if successfully inserted, False otherwise
    """
    if root is None:
        return False
    if root.data is None:
        return False
    if data < root.data:
        if root.left is None:
            root.left = BTNode(data)
            return True
        else:
            return addNodeBST(root.left, data)
    elif data > root.data:
        if root.right is None:
            root.right = BTNode(data)
            return True
        else:
            return addNodeBST(root.right, data)
    else:
        return False

# Part 5: removeNodeBST
def removeNodeBST(root:BTNode|None, data:int) -> bool:
    """Removes a node with the given value from a BST.

    :param root: (BTNode|None) Root of the BST
    :param data: (int) Value to remove
    :return: (bool) True if the node was removed, False otherwise
    """
    if root is None:
        return False
    if root.data is None:
        return False
    if data < root.data:
        if root.left is None:
            return False
        elif root.left.data == data:
            #time to remove the left node!
            node = root.left
            # no children
            if node.left is None and node.right is None:
                root.left = None
            # only left child
            elif node.right is None:
                root.left = node.left
            # only right child
            elif node.left is None:
                root.left = node.right
            # two children
            else:
                r = node.right
                root.left = node.left
                curr = root.left
                while curr and curr.right:
                    curr = curr.right
                curr.right = r
            return True
        else:
            return removeNodeBST(root.left, data)
    elif data > root.data:
        if root.right is None:
            return False
        elif root.right.data == data:
             #time to remove the right node!
            node = root.right
            # no children
            if node.left is None and node.right is None:
                root.right = None
            # only left child
            elif node.right is None:
                root.right = node.left
            # only right child
            elif node.left is None:
                root.right = node.right
            # two children
            else:
                l = node.left
                root.right = node.right
                curr = root.right
                while curr and curr.left:
                    curr = curr.left
                curr.left = l
            return True
        else:
            return removeNodeBST(root.right, data)
    else:
        return False

# Part 6: isBalance
def isBalanced(root:BTNode|None) -> bool:    
    """Checks whether a binary tree is balanced.

    :param root: (BTNode|None) Root of tree
    :return: (bool) True if balanced, False otherwise
    """
    return treeHeights(root) != -1

def treeHeights(root:BTNode|None) -> int:
    """Computes subtree heights (-1 if imbalanced).

    :param root: (BTNode|None) Root of subtree
    :return: (int) Height of the subtree or -1 if imbalanced
    """
    if root is None: return 0
    l = treeHeights(root.left)
    r = treeHeights(root.right)
    if l == -1:
        return -1
    if r == -1:
        return -1
    if abs(l - r) > 1:
        return -1
    if l > r: return l + 1 
    else: return r + 1

# Part 7: printTree 
#I plan to come back to this! As of now it is unfinished!

# def maxHeight(root:BTNode|None) -> int:
#     if root is None: return 0
#     l = maxHeight(root.left)
#     r = maxHeight(root.right)
#     if l > r: return l + 1 
#     else: return r + 1

# def treeString(root: BTNode | None, level: int, height: int, ans: list) -> str:
#     return ""    

# def printArrayTree(l:list|None) -> str:
#     tree = ""
#     bottom_el = len(l[len(l) - 1])
#     bottom_len = 2*bottom_el - 1
#     for row in l:
#         row_len = len(row) * 2 -1
#         extra = (bottom_len - row_len)//2
#         for i in range(extra):
#             tree += "  "
#         for i, el in enumerate(row):
#             if len(el) < 2:
#                 tree += "0"
#             tree += (f"{el}")
#             if i < len(row) - 1:
#                 tree += "  "
#         for i in range(extra):
#             tree += "  "
#         tree += ("\n")
#     return tree

# def printTree(root:BTNode|None) -> None:
#     height = maxHeight(root)
#     tree = [None] * height
#     for i in range(height):
#         row = ['*'] * (2 ** i)
#         tree[i] = row
#     print(tree)
#     treeString(root, 0, height, tree)
#     print(printArrayTree(tree))