class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i in ('+','-','/','*'):
                a,b = stack.pop(),stack.pop()                
                stack.append(a+b if i== '+' else b-a if i=='-' else a*b if i=='*' else int(b/a))
            else: 
                stack.append(int(i))
        return stack[0]