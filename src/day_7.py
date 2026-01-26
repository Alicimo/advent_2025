import io

import numpy as np


class Grid:
    def __init__(self, lines: list[str]) -> None:
        self.grid = np.array([list(line[:-1]) for line in lines])
        self.active_row: int = 0
        self.paths: list[int] = np.zeros(self.grid.shape[1])
        self.paths[lines[0].index("S")] = 1

    def compute(self) -> None:
        split_mask = self.grid[self.active_row + 1, :] == "^"
        cont_mask = self.grid[self.active_row + 1, :] == "."
        new_row = np.zeros(self.grid.shape[1])
        new_row[cont_mask] += self.paths[cont_mask]

        split_mask = np.pad(self.paths * split_mask, 1)
        new_row += split_mask[:-2]
        new_row += split_mask[2:]

        self.paths = new_row
        self.active_row += 1

    @property
    def total(self) -> int:
        return sum(self.paths)


def test_instructions() -> io.StringIO:
    return io.StringIO(
        (
            """\
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""
        )
    )


def main(input_file: str | None = None) -> None:
    if input_file is None:
        fhandle = test_instructions()
    else:
        fhandle = open(input_file)

    grid = Grid(fhandle.readlines())
    while grid.active_row < grid.grid.shape[0] - 1:
        print(f"Processing row {grid.active_row + 1} / {grid.grid.shape[0] - 1}")
        grid.compute()
    print(f"Total splits: {int(grid.total)}")


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
