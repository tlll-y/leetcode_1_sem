class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int

        O(n) по времени
        O(1) по памяти
        """
        a = {}
        for x in s:
            a[x] = a.get(x, 0) + 1
        for i in range(len(s)):
            if a[s[i]] == 1:
                return i
        return -1