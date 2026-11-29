class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        a = set()
        while n != 1:
            if n in a:
                return False
            a.add(n)
            b = 0
            b = sum(int(x) ** 2 for x in str(n))
            n = b
        return True