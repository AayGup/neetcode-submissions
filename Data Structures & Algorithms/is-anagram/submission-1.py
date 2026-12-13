class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters = {}
        for i in s:
            letters[i] = letters.get(i, 0) + 1
        for i in t:
            if i not in letters.keys():
                return False
            letters[i] -= 1
            if letters[i] == 0:
                del letters[i]
        if not letters:
            return True
        else:
            return False