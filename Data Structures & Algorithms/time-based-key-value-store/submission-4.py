class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        arr = self.hashmap.get(key, [])
        arr.append((value, timestamp))
        self.hashmap[key] = arr
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        arr = self.hashmap[key]
        res = self.binarySearch(arr, timestamp)
        if res != -1:
            return arr[res][0]
        else:
            return ""
        
    def binarySearch(self, nums, target):
        low = 0
        high = len(nums) - 1
        nextLowest = -1
        while low <= high:
            mid = (low + high) // 2
            if nums[mid][1] == target:
                return mid
            elif nums[mid][1] > target: 
                high = mid - 1
            else:
                # in this case, you search in the right half. Every number onwards will be larger. Current mid is the smallest
                nextLowest = mid 
                low = mid + 1
        return nextLowest
