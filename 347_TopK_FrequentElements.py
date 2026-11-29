from collections import defaultdict


class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]

        O(n log n) по времени
        O(n) по памяти
        """
        d = defaultdict(int)
        for x in nums:
            d[x] += 1
        a = sorted(d, key=d.get, reverse=True)

        return a[:k]
