class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        if k > len(s2):
            return False
        
        need = Counter(s1)
        window = Counter()

        for i, c in enumerate(s2):
            window[c] += 1
            if i >= k:
                # Gets us the left pointer
                out = s2[i - k]
                window[out] -= 1
                if window[out] == 0:
                    del window[out]
            if need == window:
                return True
        return False
        
        