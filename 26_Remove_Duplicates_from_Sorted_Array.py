class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int

        O(n log n) по времени
        O(n) по памяти
        """
        c = set(nums)
        nums[:] = sorted(c)
        k = len(c)
        return k