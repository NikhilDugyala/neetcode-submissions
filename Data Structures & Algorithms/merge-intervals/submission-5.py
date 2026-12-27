class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        merged = []
        merged.append(intervals[0])
        for interval in intervals[1:]:
            pair= merged[-1]
            if pair[1]>=interval[0]:
                pair[1]=max(interval[1],pair[1])
            else:
                merged.append(interval)
        return merged
        




        
