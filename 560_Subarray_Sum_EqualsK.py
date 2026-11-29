class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int

        O(n) по времени
        O(n) по памяти
        """
        d = {0: 1}
        pre_sm = 0
        res = 0
        for x in nums:
            pre_sm += x
            res += d.get(pre_sm - k, 0)
            d[pre_sm] = d.get(pre_sm, 0) + 1

        return res