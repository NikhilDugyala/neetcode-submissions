import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.maxheap= [-num for num in nums]
        heapq.heapify(self.maxheap)

    def add(self, val: int) -> int:
        heapq.heappush(self.maxheap,-val)
        popped = [heapq.heappop(self.maxheap) for _ in range(self.k)]
        for i in popped:
            heapq.heappush(self.maxheap,i)
        return -(popped[-1])
