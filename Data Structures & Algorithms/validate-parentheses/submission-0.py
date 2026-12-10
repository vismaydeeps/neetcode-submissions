class Solution:
    def isValid(self, s: str) -> bool:
        hash_map = { ']':'[',  ')':'(',  '}':'{'}
        stack = []
        
        for c in s:
            if c in hash_map:
                if not stack or stack.pop() != hash_map[c]:
                    return False
            else:
                stack.append(c)

        return not stack
            
