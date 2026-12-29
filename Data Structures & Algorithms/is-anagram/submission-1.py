class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countMapS = {}
        for c in s:
            countMapS[c] = countMapS.get(c, 0) + 1
        

        for c in t:
            if c not in countMapS:
                return False
            countMapS[c] -= 1

        for c in countMapS:
            if countMapS[c] != 0: return False
        return True

        
