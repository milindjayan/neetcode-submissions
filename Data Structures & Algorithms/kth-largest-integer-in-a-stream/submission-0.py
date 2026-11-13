import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.maxSize = k
        heapq.heapify(self.heap)
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        if len(self.heap) == self.maxSize:
            curr_min = heapq.heappop(self.heap)
            if curr_min < val:
                heapq.heappush(self.heap, val)
            else:
                heapq.heappush(self.heap, curr_min)
        else:
            heapq.heappush(self.heap, val)
        return self.heap[0]

        
