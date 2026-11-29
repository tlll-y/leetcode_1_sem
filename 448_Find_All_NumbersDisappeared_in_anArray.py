class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]

        O(n) по времени
        O(n) по памяти
        """
        a = []
        b = set(nums)
        for i in range(1, len(nums)+1):
            if i not in b:
                a.append(i)
        return a