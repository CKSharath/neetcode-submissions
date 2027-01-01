class Solution:
    def isValid(self, s: str) -> bool:
        s=[]
        for i in s:
            if i=='(' or '{' or '[':
                s.append(i)
            if s[-1] and ( (i==')' and s[-1]=='(' ) or (i=='}' and s[-1]=='{' ) or (i==']' and s[-1]=='[' )):
                s.pop()
        return len(s)==0