class Solution:
    def isValid(self, s: str) -> bool:
        congruent = {")": "(", "}":"{", "]": "["}
        stack = []
        for character in s:
            if character in congruent:
                    if len(stack) == 0 or stack[-1] != congruent[character]:
                        return False
                    else:
                        stack.pop()
            else:
                stack.append(character)
        if len(stack) == 0:
            return True
        return False
