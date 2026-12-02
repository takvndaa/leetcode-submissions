class Solution:
    def isValid(self, s: str) -> bool:
        # Input: str  of parentheses
        # Output: bool whether every open parentheses is closed in oreder they were opened and no extra parentheses left
        # Constraints: s length 1 to 1000
        # Examples: "[]", true
        # "([{}])", true
        # "[(])", false
        # Test cases: "[", false only one bracket
        # "((", false, no close brackets
        # "(]", wrong close bracket
        # "[]}", false, odd number of of brackets
        # "[({})]", true, even number of brackets, every close bracket matches most recent unclosed open bracket
        # "([]{}()), true, even number of brackets, every close bracket matches most recent unclosed open bracket"
        # Solution, match close brackets to their open brackets
        # go through str pushing open bracking to a stack
        # for each close bracket check if theres an open bracket on the stack and if it matches
        # if you make it through the str is valid

        matches = {
            "]": "[",
            "}": "{",
            ")": "("
        }

        stack = []

        for c in s:
            if  c in matches:
                if not stack:
                    return False
                last = stack.pop()
                if last != matches[c]:
                    return False
            else:
                stack.append(c)
        
        return len(stack) == 0

        