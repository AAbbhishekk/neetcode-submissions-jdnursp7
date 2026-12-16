class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = {"}":"{","]":"[",")":"("}

        for i in range(len(s)):

            if s[i] not in map:
                stack.append(s[i])
            else:
                if not stack or stack[-1]!=map[s[i]]:
                    return False

                stack.pop()

        return len(stack)==0
        