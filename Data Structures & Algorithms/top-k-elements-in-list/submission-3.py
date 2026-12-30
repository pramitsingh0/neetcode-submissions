class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for _ in range(len(nums) + 1)]
        countMap = collections.Counter(nums)

        for n in countMap:
            bucket[countMap[n]].append(n)
        res = []
        for i in range(len(bucket) - 1, 0, -1):
            while bucket[i]:
                res.append(bucket[i].pop())
                if len(res) == k:
                    return res
        return res


