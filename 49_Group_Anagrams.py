from collections import defaultdict


class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d = defaultdict(list)
        for i in strs:
            s = "".join(sorted(i))
            d[s].append(i)

        return list(d.values())
