import numpy as np
from scipy.signal import convolve2d


class Solver:
    def __init__(self, grid: str) -> None:
        self.total = 0
        self.grid = np.array(
            [[1 if c == "@" else 0 for c in line] for line in grid.split()]
        )

    def compute(self) -> None:
        while True:
            counts = convolve2d(
                self.grid, [[1, 1, 1], [1, 0, 1], [1, 1, 1]], mode="same"
            )
            accesible = (counts < 4).astype(int)
            removeable = accesible * self.grid
            if removeable.sum() == 0:
                break
            self.total += removeable.sum()
            self.grid -= removeable


def test_instructions() -> str:
    return """
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
""".strip()


def main(input_file: str | None = None) -> None:
    if input_file is not None:
        with open(input_file, "r") as f:
            grid = f.read().strip()
    else:
        grid = test_instructions()
    solver = Solver(grid)
    solver.compute()
    print("Total removed:", solver.total)


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
