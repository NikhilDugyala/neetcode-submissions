from collections import defaultdict
import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def compute_distance(point):
            x2,y2 = point[0],point[1]
            x1,y1 = 0,0
            return math.sqrt(math.pow((x2-x1),2) + math.pow((y2-y1),2))
        
        distances = [compute_distance(x) for x in points]
        freqs= defaultdict()
        points_list = [i for i in range(0,len(points))]
        for point,distance in zip(points_list,distances):
            freqs[point]=distance
        
        heaps= [(distance,point) for point,distance in freqs.items()]
        heapq.heapify(heaps)
        out=[]
        for _ in range(k):
            distance,point = heapq.heappop(heaps)
            out.append(points[point])
        return out


        