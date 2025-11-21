from my_class import Stacks

stack = Stacks()

print(stack.items)

stack.insert('a')
stack.insert('b')
stack.insert('c')

print(stack.items)

for i in range(1,4):
    stack.remove()
    print(stack.items)
    