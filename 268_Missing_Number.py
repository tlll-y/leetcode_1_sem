class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int

        O(n log n) по времени
        O(n) по памяти
        """
        a = sorted(nums)
        b = list(range(len(nums) + 1))
        for i in range(len(a)):
            if a[i] != b[i]:
                return b[i]
        return b[-1]