class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # Inputs: str arr operations
        # Output: sum of arr of scores recorded from operations
        # Constraints: operations len 1: 1001
        # Operations[i] is int in range +/- 30000
        # Operations[i] is char +, C or D and will always be valid
        # Examples: ["1", "2", "+", "C", "5", "D"], [1, 2, 5, 10], sum = 18
        # ["5", "D", "+", "C"], [5, 10], sum = 15
        # Test cases: ["1"], [1], sum = 1
        # ["1", "C"]: [], sum = 0
        # ["1", "D"]: [1, 2], sum = 3
        # ["1", "2", "+"], [1, 2, 3], sum = 6

        # Solution: Stack, Dynamic Array

        stack = []
        for op in operations:
            if op == "C":
                stack.pop()
            elif op == "D":
                stack.append(2 * stack[-1])
            elif op == "+":
                last = stack.pop()
                new = last + stack[-1]
                stack.append(last)
                stack.append(new)
            else:
                stack.append(int(op))
        
        if stack:
            return sum(stack)
        return 0


        