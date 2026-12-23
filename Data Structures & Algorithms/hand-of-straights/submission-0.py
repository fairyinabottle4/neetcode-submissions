class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        # We initialise a dictionary to keep track of the numbers available in the hand (key), and the frequency it appears in the array (value)
        store = {}
        for num in hand:
            store[num] = store.get(num, 0) + 1

        heap = list(set(hand))
        heapq.heapify(heap)
        # We need to use a min heap, but we are only using a min heap to identify the minimum. When count in the dict becomes 0, pop from the heap. We use a set to remove duplicates from the min heap. 
        
        # while the heap is not empty, get the first element from the heap. This will be the min number for the start of each group. While the array length is less than groupSize, find the next numToAdd. If it exists in the dict, decrement by 1. If it doesn't exist can return False immediately. 
        while heap:
            groupLength = 0 # start a new group
            numToAdd = heap[0] # minimum
            
            while groupLength < groupSize:
                if numToAdd not in store:
                    return False
                if numToAdd in store:
                    store[numToAdd] -= 1 # decrement store value
                if store[numToAdd] == 0: # pop and delete if 0
                    heapq.heappop(heap)
                    del store[numToAdd]
                numToAdd += 1 # update 
                groupLength += 1 # increment group length

        return True