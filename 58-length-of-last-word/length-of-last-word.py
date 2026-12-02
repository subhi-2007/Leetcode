class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        for i in range(len(s)):
            words = s.split()
        return len(words[-1])