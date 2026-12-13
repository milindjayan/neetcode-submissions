from collections import defaultdict

class Solution:
    def partitionLabels(self, s: str) -> List[int]:

        charLastIndex = defaultdict(int)

        start = 0
        end = 0

        res = []

        for i, char in enumerate(s):
            charLastIndex[char] = i
        
        for i, char in enumerate(s):
            end = max(end, charLastIndex[char])
            if i == end:
                res.append(end - start + 1)
                start = i + 1
        return res

        




        