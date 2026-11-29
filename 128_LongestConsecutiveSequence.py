class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int

        O(n) по времени
        O(n) по памяти
        """
        d = {}
        res = 0
        for x in nums:
            if x not in d:
                left = d.get(x-1, 0)
                right = d.get(x+1, 0)
                k = left + right + 1
                d[x] = k
                d[x-left] = k
                d[x+right] = k
                res = max(res, k)

        return res