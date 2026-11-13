class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mappings = {"]": "[","}": "{",")": "("}
        for elem in s:
            if elem  not in mappings:
                stack.append(elem)
            else:
                if len(stack) == 0:
                    return False
                last_elem = stack.pop()
                if mappings[elem] != last_elem:
                    return False
        return len(stack) == 0

        