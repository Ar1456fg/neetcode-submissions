class MinStack:

    def __init__(self):
        self.stack = []
        self.minlist = []

    def push(self, val: int) -> None:
        if self.stack:
            self.minlist.append(min(self.minlist[-1], val))
        else: 
            self.minlist.append(val)
        self.stack.append(val)


    def pop(self) -> None:
        self.minlist.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minlist[-1]
