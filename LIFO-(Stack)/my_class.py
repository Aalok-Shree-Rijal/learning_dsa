class Stacks:
    def __init__(self):
        self.items = []
    def insert(self, item):
        return self.items.append(item)
    def remove(self):
        if self.items:
            return self.items.pop()
        else:
            return None
    def peek(self):
        if self.items:
            return self.items[-1]
        else:
            return None