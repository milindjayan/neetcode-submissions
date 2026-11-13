import heapq

class Solution(object):

    def __init__(self):
        self.heap = []
        heapq.heapify(self.heap)

    def lastStoneWeight(self, stones):
        """
        :type stones: List[int]
        :rtype: int
        """
        for elem in stones:
            heapq.heappush(self.heap, elem * (-1))
        return self.simulate()
    
    def simulate(self):
        if len(self.heap) == 0:
            return 0
        if len(self.heap) == 1:
            return self.heap[0] * (-1)
        max_elem = heapq.heappop(self.heap) * (-1)
        second_max_elem = heapq.heappop(self.heap) * (-1)
        remaining = abs(max_elem - second_max_elem)
        if remaining > 0:
            heapq.heappush(self.heap, remaining * (-1))
        return self.simulate()

        