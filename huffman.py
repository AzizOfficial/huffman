"""
    File: huffman.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program narrows down words 
    to the vocabulary of a text by statistically determining
    if words can be put together using Markov Chain analysis
    and prints out random text
"""

# Sourced from Review Guide Midterm 2
class BinaryTree:
    """This class represents a BinaryTree

       The class defines the methods for constructing a binary tree.
       Getter methods are designed to return right, left or a value of 
       a node. Also, a string represenation method has been defined to 
       return value, left, and right as a string.
    """
    def __init__(self, value):
        """
            This function is the constructor of the class. 
            it takes a value and sets it's right and left
            node values as None. It constructs each node.
            
            Parameters:
                value: a integer
            
            Returns:
                None
        """
        self._value = value
        self._right = None
        self._left = None 
    
    def value(self):
        return self._value 
    
    def left(self):
        return self._left
    
    def right(self):
        return self._right
    
    def __str__(self):
        return f"{self._value}: {self._left}, {self._right}"
def read(file):
    """
    This function reads the file and returns the preorder,
    inorder and sequence.
        Parameters:
            file: a text file
        Returns:
        seq: the sequence in string form
        preorder_lst: a list of integers
        inorder_lst: a list of integers
    """
    f = open(file, "r")
    lines = f.readlines()
    preorder = lines[0].strip().split()
    inorder = lines[1].strip().split()
    encoded = lines[2].strip().split()
    
    # converts preorder and inorder to a list of integers
    preorder_lst = []
    for x in preorder:
        preorder_lst.append(int(x))
    inorder_lst = []
    for z in inorder:
        inorder_lst.append(int(z))
    
    return preorder_lst, inorder_lst, encoded


def build_tree(preorder, inorder):
    """
    This function builds a tree using preorder
    and inorder traversals
        Parameters:
            preorder: the preorder traversal
        Returns:
        seq: the sequence in string form
        preorder_lst: a list of integers
        inorder_lst: a list of integers
    """
    if not preorder or not inorder:
        return None 
    else:
        root_node = preorder[0]
        index = None
        for i in range(len(inorder)):
            if inorder[i] == root_node:
                index = i
        # gets the left and right side of inorder 
        left_inorder = inorder[:index]
        right_inorder = inorder[index+1:]
        # gets the left and right of preorder using the inorder
        left_preorder = preorder[1:][:len(left_inorder)]
        right_preorder = preorder[1:][len(left_inorder):]
        # builds the left and right branches of the tree
        left_b = build_tree(left_preorder, left_inorder)
        right_b = build_tree(right_preorder, right_inorder)
        
        # creates tree and adds left and right nodes
        tree = BinaryTree(root_node)
        tree._left = left_b
        tree._right = right_b
        
        return tree

def postorder(tree):
    """
    This function does postorder traversal of a tree
    and returns the values in postorder format
        Parameters:
            tree: a Binary tree
        Returns:

    """
    if tree == None:
        return []
    else:
        return postorder(tree.left()) + postorder(tree.right()) + [tree.value()]
    

def decode(tree, encoded):
    """
    This function does postorder traversal of a tree
    and returns the values in postorder format
        Parameters:
            tree: a Binary tree
        Returns:
            
    """
    decoded = []
    cur = tree
    
    # check each bit in encoded sequence
    for b in range(len(encoded[0])):
            # if its a 1 go right
            if encoded[0][b] == "1":
                cur = cur.right()
                # if its a leaf node append to decoded and update tree
                if cur == None:
                    return ""
                if cur.left() == None and cur.right() == None:
                    decoded.append(cur.value())
                    cur = tree
            # if its a 0 go left
            if encoded[0][b] == "0":
                cur = cur.left()
                if cur == None:
                    return ""
                # if its a leaf node append to decoded and update tree
                if cur.left() == None and cur.right() == None:
                    decoded.append(cur.value())
                    cur = tree
    return decoded
 
def main():
    file = input("Input file: ")
    preorder_lst, inorder_lst, encoded = read(file)
    tree = build_tree(preorder_lst, inorder_lst)
    decoded = decode(tree, encoded)
    postorder_lst = postorder(tree)

    # prints the postorder and decoded sequence as strings
    postorder_str = ""
    for i in postorder_lst:
        postorder_str += str(i) + " "
    decoded_str = ""
    for i in decoded:
        decoded_str += str(i)
    print(postorder_str)
    print(decoded_str)

main()