# Implement your Node class here
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


#DESIGN MEMO
# Why is a stack the right choice for undo/redo?
# A stack is the right choice for an Undo/Redo System because it
# behaves in a Last In, First Out manner, meaning the the most recent
# action is the first one you can undo. The redo function works in the
# same way. 
# 
# Why is a queue better suited for the help desk?
# a queue is better suited for a help desk because inversive to stacks it uses a First
# In, First Out method. Like with a help desk the first person to sign in is goint to
# be the first person helped. The manner in which a queue works is entirely complementary
# to the way a help desk operates. 
#
#How do your implementations differ from Python’s built-in lists?
# My implementations differ from Python's built-in lists in that they are
# specifically designed to handle data in a linear fashion, with nodes
# pointing to the next element, whereas Python's lists are dynamic arrays
# that allow for random access and resizing. This makes my implementations
# more efficient for stack and queue operations, which primarily involve
# adding and removing elements from one end (for stacks) or both ends (for queues).