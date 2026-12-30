class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexMap = {}
        for i, n in enumerate(nums):
            indexMap[n] = i
        
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in indexMap and i != indexMap[diff]:
                return [i, indexMap[diff]]
        return [-1, -1]