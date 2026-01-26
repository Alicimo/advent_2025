import io

import numpy as np
from scipy.spatial.distance import cdist


class Grid:
    def __init__(self, lines: list[str]) -> None:
        self.points = np.array([line.strip().split(",") for line in lines], dtype=int)
        self.dist = cdist(self.points, self.points, metric="euclidean")

    def compute(self) -> None:
        values = np.sort(self.dist[np.triu_indices_from(self.dist, k=1)])
        limit = 0
        while True:
            limit += 1
            threshold = values[limit]
            connections = np.ones_like(self.dist, dtype=int) * (self.dist < threshold)

            visisted = set()
            clusters = []
            for i in range(connections.shape[0]):
                if i in visisted:
                    continue
                points = {}
                points_new = {i}
                while points_new != points:
                    points = points_new
                    points_new = points | set(
                        np.where(connections[list(points), :] == 1)[1]
                        .astype(int)
                        .tolist()
                    )
                visisted = visisted | points_new
                clusters.append(points_new)
            print(limit, len(clusters))
            if len(clusters) == 1:
                break
        x, y = np.where(self.dist == values[limit - 1])
        print(f"Distance: {self.points[x[0]][0] * self.points[y[0]][0]}")


def test_instructions() -> io.StringIO:
    return io.StringIO(
        (
            """\
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
"""
        )
    )


def main(input_file: str | None = None) -> None:
    if input_file is None:
        fhandle = test_instructions()
    else:
        fhandle = open(input_file)

    grid = Grid(fhandle.readlines())
    grid.compute()


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
