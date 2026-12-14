class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        result = float("inf")
        n = len(s)
        for i in range(n):
            if s[i] == s[n-i-1]:
                result = min(result, i)
        return result if result != float("inf") else -1