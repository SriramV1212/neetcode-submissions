class Solution:
    def checkValidString(self, s: str) -> bool:

        open_stack = []
        star_stack = []

        for i in range(len(s)):

            if s[i]=="(":
                open_stack.append(i)
            elif s[i]==")":
                if open_stack:
                    open_stack.pop()
                elif star_stack:
                    star_stack.pop()
                else:
                    return False
                
            elif s[i]=="*":
                star_stack.append(i)

        while open_stack and star_stack:
            if open_stack[-1] < star_stack[-1]:
                open_stack.pop()
                star_stack.pop()
            else:
                return False


        if not open_stack:
            return True
        else:
            return False

            


        