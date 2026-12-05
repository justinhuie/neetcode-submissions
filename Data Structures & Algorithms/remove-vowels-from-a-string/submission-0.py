class Solution:
    def removeVowels(self, s: str) -> str:
        res = str.maketrans("", "", "aeiou")
        s = s.translate(res)
        return s

