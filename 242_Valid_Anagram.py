class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool

        O(n + m) по времени
        O(1) по памяти
        """
        a = {}
        b = {}
        for x in s:
            a[x] = a.get(x, 0) + 1
        for x in t:
            b[x] = b.get(x, 0) + 1
        return a == b