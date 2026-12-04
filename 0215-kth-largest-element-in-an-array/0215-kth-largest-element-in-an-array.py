import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        for ele in nums:
            heapq.heappush(heap,ele)
            if len(heap)>k:
                heapq.heappop(heap)
        return heap[0]
        