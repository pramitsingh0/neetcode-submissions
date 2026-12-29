class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        watches = set()

        for n in nums:
            if n in watches:
                return True
            watches.add(n)
        return False