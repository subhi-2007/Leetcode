class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        sentence = sentence.lower()
        
        for ch in "abcdefghijklmnopqrstuvwxyz":
            if ch not in sentence:
                return False
        return True        