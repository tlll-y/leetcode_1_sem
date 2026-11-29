class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]

        O(n^2) по времени
        O(n) по памяти
        """
        tr = [[1]]
        for i in range(1, numRows):
            a = tr[-1]
            b = [1] + [a[j] + a[j + 1] for j in range(len(a) - 1)] + [1]
            tr.append(b)

        return tr
