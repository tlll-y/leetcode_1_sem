class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool

        O(n) по времени
        O(n) по памяти
        """
        dist = {}
        for i in range(len(nums)):
            x = nums[i]
            if x not in dist:
                dist[x] = [i, float("inf")]
            else:
                dist[x][1] = min(dist[x][1], i - dist[x][0])
                dist[x][0] = i
        for x in dist:
            if dist[x][1] <= k:
                return True
        return False
