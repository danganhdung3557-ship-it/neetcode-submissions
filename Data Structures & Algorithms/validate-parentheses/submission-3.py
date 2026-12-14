class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")": "(", "]": "[", "}": "{" } #-> hashmap to match with the parentheses.

        #stack method
        stack = []

        for c in s: #->iterate each element inside the s (string)

            #if c is in closeToOpen
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]: #-> ")" == "("
                    stack.pop() #-> removes it from stack of list
                else:
                    return False #-> if it is not match
            else:
                stack.append(c)
        return True if not stack else False #-> return if stack is empty

