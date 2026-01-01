'''
An Abstract Data Type (ADT) is a theoretical model for data types. It is defined by its 
behavior (semantics) from the point of view of a user, specifically in terms of:

The Data: What kind of data is stored.

The Operations: What operations can be performed on that data.

Crucial Point: It is called "Abstract" because it separates the interface (what it does) 
from the implementation (how it does it). The user of an ADT does not need to know how the 
data is stored in memory or how the algorithms work; they only need to know how to use the 
methods.
'''

class Stack:
    def __init__(self):
        # We use a private list to store data
        self._items = []

    def push(self, item):
        """Add item to the top of the stack"""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item"""
        if not self.is_empty():
            return self._items.pop()
        return "Stack is Empty"

    def peek(self):
        """Look at the top item without removing"""
        if not self.is_empty():
            return self._items[-1]
        return "Stack is Empty"

    def is_empty(self):
        """Check if stack is empty"""
        return len(self._items) == 0

my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
print(my_stack.peek())  # Output: 20
print(my_stack.pop())   # Output: 20
print(type(my_stack))