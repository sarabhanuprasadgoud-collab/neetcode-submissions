class Solution:
    matching = {
        ')' : '(',
        '}' : '{',
        ']' : '[',
    }

    def __init__(self): 
        self.stack = []
    
    def push(self, n): 
        self.stack.append(n)

    def pop(self): 
        if len(self.stack) > 0:
            return self.stack.pop()
        else: 
            return None
        
    def peek(self):
        return self.stack[-1] if self.stack else None

    def isValid(self, s: str) -> bool:
        self.stack = []
        for bkt in s:
            if bkt in Solution.matching:
                if self.peek() != Solution.matching[bkt]:
                    return False
                self.pop()
            else:
                self.push(bkt)
        return not self.stack