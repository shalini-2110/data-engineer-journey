class Solution:
    def distanceBetweenBusStops(self, distance: List[int], start: int, destination: int) -> int:
        a = min(start, destination)
        b = max(start, destination)

        d1 = sum(distance[a:b])
        d2 = sum(distance) - d1

        return min(d1, d2)
