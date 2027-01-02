import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [(-i) for i in nums]
        heapq.heapify(heap)
        out = []
        for _ in range(k):
            out.append(-(heapq.heappop(heap)))
        return out[k-1]
        