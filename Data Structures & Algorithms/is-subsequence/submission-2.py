class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s:
            return True
        iterator = 0
        end = len(s) - 1
        for char in t:
            if char == s[iterator]:
                if iterator == end:
                    return True
                iterator += 1
        return False

        