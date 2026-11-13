class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        def backtrack(left_count, right_count, curr_set):
            if left_count > n or right_count>n:
                return
            if left_count == n and right_count == n:
                res.append("".join(curr_set))
                return
            if left_count < n:
                curr_set.append('(')
                backtrack(left_count + 1, right_count, curr_set)
                curr_set.pop()
            if right_count < left_count:
                curr_set.append(')')
                backtrack(left_count, right_count+1, curr_set)
                curr_set.pop()
        backtrack(0, 0, [])
        return res
        