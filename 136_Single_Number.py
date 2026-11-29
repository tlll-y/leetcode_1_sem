class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int

        O(n) по времени
        O(n) по памяти
        """
        a = set()
        for x in nums:
            if x in a:
                a.remove(x)
            else:
                a.add(x)
        return a.pop()