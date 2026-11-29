class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        output = []
        # i is your right pointer
        for i in range(len(nums)):
            # python uses a min heap by default, so we negate the number to make it a max heap
            heapq.heappush(heap, (-nums[i], i))
            # this makes sure that i is big enough for there to be a left pointer. In other words, the window is viable. 
            if i >= k - 1:
                # this means, while the heap element is still in the window. Remove all elements that are not in the window
                while heap[0][1] <= i - k:
                    # remove the smallest element in the heap
                    heapq.heappop(heap)
                # insert the maximum value in the pq to the output array
                output.append(-heap[0][0])

        return output
        