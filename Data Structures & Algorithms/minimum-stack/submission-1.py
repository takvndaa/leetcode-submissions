class MinStack:
    # Design minStack
    # push, pop, top and getMin operations should be constant time
    # Stack can be dynamic array or linked list
    # Constant time access to the minimum can be instantiated

    def __init__(self):
        self.data = []
        self.size = 0
        self.minimum_index = -1


    def push(self, val: int) -> None:
        self.data.append(val)
        self.size += 1
        if self.minimum_index == -1:
            self.minimum_index = 0
        else:
            if val < self.data[self.minimum_index]:
                self.minimum_index = self.size - 1
            

    def pop(self) -> None:
        if self.data[-1] == self.data[self.minimum_index]:
            self.data.pop()
            self.size -= 1
            if not self.data:
                self.minimum_index = -1
            else:
                minimum =  min(self.data)
                self.minimum_index = self.data.index(minimum)
        else:
            self.data.pop()
            self.size -= 1
        
        

    def top(self) -> int:
        return self.data[-1]
        

    def getMin(self) -> int:
        return self.data[self.minimum_index]
        
