import io
from ast import expr_context

import numpy as np
from tqdm import tqdm


class Grid:
    def __init__(self, lines: list[str]) -> None:
        self.points = np.array([line.strip().split(",") for line in lines], dtype=int)
        self.grid = np.zeros(np.max(self.points, axis=0) + 1, dtype=int)
        for i in range(self.points.shape[0]):
            x = sorted(self.points[(i - 1, i), 0])
            y = sorted(self.points[(i - 1, i), 1])
            self.grid[x[0] : x[1] + 1, y[0] : y[1] + 1] = 1

    def compute(self) -> None:
        self._line_fill()
        print("Integral grid")
        integral = self.grid.cumsum(axis=0).cumsum(axis=1)

        print("Finding biggest area...")
        biggest_area = 0
        for i in tqdm(range(self.points.shape[0])):
            for j in range(i + 1, self.points.shape[0]):
                x = sorted(self.points[(i, j), 0])
                y = sorted(self.points[(i, j), 1])
                expected = (x[1] - x[0] + 1) * (y[1] - y[0] + 1)
                actual = (
                    integral[x[1], y[1]]
                    - integral[x[0] - 1, y[1]]
                    - integral[x[1], y[0] - 1]
                    + integral[x[0] - 1, y[0] - 1]
                )
                if expected == actual and expected > biggest_area:
                    biggest_area = expected
                    best = (i, j)

        print(biggest_area)
        print(best)
        print(self.points[best, :])

    def _line_fill(self) -> None:
        for i in tqdm(range(self.grid.shape[0])):
            intersects = np.where(self.grid[i, :] == 1)[0]
            intersects = intersects[
                (np.diff(intersects, prepend=False) != 1)
                | (np.diff(intersects, append=False) != 1)
            ]
            if intersects.size:
                for j in range(0, intersects.size - 1, 2):
                    start = intersects[j]
                    end = intersects[j + 1]
                    self.grid[i, start + 1 : end] = 2
        self.grid[self.grid == 2] = 1
        print("Filled!")

    def _flood_fill(self) -> None:
        flood = [self._flood_start()]
        i = 0
        while flood:
            if (i % 10000) == 0:
                print(f"Flood steps: {i}")
            start = flood.pop()
            if self.grid[*start] == 2:
                continue
            self.grid[*start] = 2
            for offset in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                neighbor = tuple(np.array(start) + np.array(offset))
                try:
                    if self.grid[neighbor] == 0:
                        flood.append(neighbor)
                except IndexError:
                    continue
            i += 1

    def _flood_start(self) -> tuple[int, int]:
        for i in range(self.points.shape[0]):
            middle = np.mean(self.points[(i - 1, i), :], axis=1, dtype=int)
            for offset in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                start = middle + np.array(offset)
                try:
                    if self.grid[*start] == 1:
                        continue
                    counts = np.sum(self.grid[start[0], start[1] : self.grid.shape[1]])
                except IndexError:
                    continue
                if counts % 2 == 1:
                    return start
        raise ValueError("No valid flood start found")


def test_instructions() -> io.StringIO:
    return io.StringIO(
        (
            """\
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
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
