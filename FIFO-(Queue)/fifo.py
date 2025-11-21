from my_class import Queue

line = Queue()

print(line.items)

line.insert("Jhon")
line.insert("Ram")
line.insert("Hari")

print(line.items)

for i in range(1,4):
    line.remove()
    print(line.items)