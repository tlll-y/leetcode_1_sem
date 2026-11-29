from collections import defaultdict


class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]

        O(n * m log(m + 1)) по времени
        O(n * m) по памяти
        """
        d = defaultdict(list)
        for i in strs:
            s = "".join(sorted(i))
            d[s].append(i)

        return list(d.values())
