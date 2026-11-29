class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()  # store indices in the queue
        l = r = 0

        while r < len(nums):
            # if the right most elements are smaller than the current r index element, remove them, and append r. This condition guarantees that the largest value will always be at index 0. 
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # this condition checks whether the left most is still in the window
            if l > q[0]:
                q.popleft()

            # if r + 1 exceeds the window size
            if (r + 1) >= k:
                output.append(nums[q[0]])
                # increment l to maintain window size
                l += 1
            r += 1

        return output