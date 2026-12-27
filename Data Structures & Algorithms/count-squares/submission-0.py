class CountSquares:

    def __init__(self):
        self.store = Counter()

    def add(self, point: List[int]) -> None:
        self.store[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        for pt in self.store:
            qx, qy = point[0], point[1]
            x, y = pt[0], pt[1]
            if qx == x and qy == y:
                continue
            side_1 = abs(y - qy)
            side_2 = abs(x - qx)
            if side_1 == side_2:
                res += self.store[pt] * self.store[(x, qy)] * self.store[(qx, y)]
        return res
