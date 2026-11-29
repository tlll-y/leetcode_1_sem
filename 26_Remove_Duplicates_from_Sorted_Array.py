class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c = set(nums)
        nums[:] = sorted(c)
        k = len(c)
        return k