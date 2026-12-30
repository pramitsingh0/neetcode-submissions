class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set(nums)

        res = 0
        
        for n in hashSet:
            # if n - 1 is not in hashSet then it's the start of a new sequence
            if n - 1 not in hashSet:
                count = 0
                curNum = n
                while curNum in hashSet:
                    count += 1
                    curNum += 1
                res = max(count, res)
        return res

                    