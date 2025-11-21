class  Queue:
    def __init__(self):
        self.items = []
    def peek(self):
        if self.items:
            return self.items[0]
    def insert(self,item):
        return self.items.append(item)
    def remove(self):
        if self.items:
            return self.items.pop(0)