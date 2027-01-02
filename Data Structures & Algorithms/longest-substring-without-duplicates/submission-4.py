class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        watched = set()
        res = 0
        for r in range(len(s)):
            while s[r] in watched:
                watched.remove(s[l])
                l += 1
            watched.add(s[r])
            res = max(res, r - l + 1)
        return res

