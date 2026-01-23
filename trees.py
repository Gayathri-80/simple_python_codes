                                            ##Trees##
##Trees are non linear data structure where data is arranged in an hirerchical form
## a path connecting two nodes is called edge
## if it is having atlest one child then it is called as ***internal nodes****
## all the nodes which are at the low level or which are not having any child nodes are called ***external nodesor leaf nodes***
## degree of node is know as no of child nodes
## ***ancestors*** are at the top level
## ***decendant*** are at the low level
## ***siblings*** will share the same parent
##level will be start from the root node
##root node--->level 0
## height or depth:- longest path from the root node to last node

###Types of trees##
#1.general tree:No restriction on the number of children a node can have
#2.binary tree:Each node has at most two children.
    ##properties of binary tree:
        ##1.maximum nodes at level L is 2**L
        ##2.if height of root is 0 the max no of nodes at height  h is 2**h+1-1
        ##3.min no of nodes at height h is h+1
        ##4.in a left or right skewed  tree the height is(log2n)
#3.ternary tree:Each node has at most three children.
#4.n-ary tree:Each node has at most 'n' children.


## operation binary tree##
#1.insertion
#2.deletion
#3.searching
#4.dispaly or traversal:two types
              #1.level order or BFS
              #2.DFS:three types
                    #1.inorder:left->root-->right
                    #2.preoreder:root-->left-->right
                    #3.postoreder:left-->right-->root
#5.finding height or depth of the tree


##binary search tree
##the disadvantage of using binary tree is it take O(n)i.e n->no of nodes to search of a key
## binary search tree have two children where left child is always less than the root node and right child is greater than the root node













                     
