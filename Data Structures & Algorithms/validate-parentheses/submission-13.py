class Solution:
    valid = {
        '(' : ')',
        '{' : '}',
        '[' : ']',
    }

    def __init__(self):
        self.stack = []
        self.length = 0
    
    def push(self, n):
        self.stack.append(n)

    def pop(self):
        if len(self.stack) > 0:
            return self.stack.pop()

    def peek(self):
        return self.stack[-1]

    def isValid(self, s: str) -> bool:
        brackets = list(s)
        self.length = len(brackets)
        for bkt in brackets:
            if not self.stack:                      # When the stack is empty 
                if bkt in Solution.valid.values():  # 1st element in ')}]'.
                    return False
                else:
                    self.push(bkt)
            else:
                top_element = self.peek()
                if bkt in Solution.valid.keys():                # '({['
                    if top_element in Solution.valid.keys():    # '({[' 
                        self.push(bkt)
                    else:                                       # ')}]'
                        if Solution.valid[top_element] == bkt:
                            self.pop()
                        else:
                            return False
                else:                                           # ')}]'
                    if top_element in Solution.valid.values():  # ')}]'
                        self.push(bkt)
                    else:                                       # '({['
                        if Solution.valid[top_element] == bkt:
                            self.pop()
                        else:
                            return False
        if self.stack:
            return False
        return True


            
        
    
            
        