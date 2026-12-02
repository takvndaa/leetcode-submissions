class MinStack:
    # Design min stack
    # Support push, pop, top and get min in constant time
    # Brute force solution get min is linear time
    # Can achieve constant time using a tuple as an auxillary data structure
    # initialize stack as dynamic array
    # for operation, if push, push element and current minimum
    # if pop pop element
    # if top return element
    # if get min return current min

    def __init__(self):
        self.data = []
        

    def push(self, val: int) -> None:
        if not self.data:
            self.data.append((val, 0))
        else:
            index = self.data[-1][1]
            curr_min = self.data[index][0]
            if val > curr_min:
                self.data.append((val, index))
            else:
                index = len(self.data)
                self.data.append((val, index))   

    def pop(self) -> None:
        self.data.pop()
        

    def top(self) -> int:
        return self.data[-1][0]
        

    def getMin(self) -> int:
        index = self.data[-1][1]
        return self.data[index][0]
        
