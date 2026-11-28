class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid_in = ['(', '[', '{']
        valid_out = {
            '(':')',
            '{': '}',
            '[': ']'
        }
        if len(s) <=1:
            return False 
        for i in s:
            if i in valid_in:
                stack.append(i)

            else:
                if stack and valid_out[stack[-1]] == i:
                    stack.pop()
                else:
                    return False
        return not stack

        # print(valid[s[0]])