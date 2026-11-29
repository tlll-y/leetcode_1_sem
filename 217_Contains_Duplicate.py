class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool

        O(n) по времени
        O(n) по памяти
        """
        a = set(nums)
        if len(a) < len(nums):
            return True
        return False