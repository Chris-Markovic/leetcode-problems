#My solution: time complexty O(1) for all operations, I use two seperate stacks to keep track of the stack itself and
#a second one for its minimum


class MinStack:

    def __init__(self):
        self.myStack = []
        self.minStack = []

    def push(self, value: int) -> None:
        self.myStack.append(value)

        if not self.minStack or value < self.minStack[-1]:
            self.minStack.append(value)
        else:
            self.minStack.append(self.minStack[-1])

    def pop(self) -> None:
        if self.myStack:
            self.myStack = self.myStack[:-1]
            self.minStack = self.minStack[:-1]

    def top(self) -> int:
        return self.myStack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]


