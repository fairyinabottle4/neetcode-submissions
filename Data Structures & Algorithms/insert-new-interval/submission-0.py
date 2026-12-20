class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        newList = []
        inserted = False

        # append all intervals to the output list that have an end value smaller than the start value of the new interval
        for i in range(len(intervals)):
            if intervals[i][1] < newInterval[0]:
                newList.append(intervals[i])

            elif intervals[i][0] > newInterval[1]:
              newList.append(newInterval)  
              newList.extend(intervals[i:])
              inserted = True
              break

            else:
                # overlapping
                newInterval = [
                    min(intervals[i][0], newInterval[0]),
                    max(intervals[i][1], newInterval[1])
                ]

        if not inserted:
            newList.append(newInterval)

        return newList