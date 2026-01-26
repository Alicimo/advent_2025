import io
from operator import add, mul

import numpy as np


class Problem:
    def __init__(self, operator: str):
        self.operator = add if operator == "+" else mul
        self.total = 0 if operator == "+" else 1

    def compute(self, var: int) -> None:
        self.total = self.operator(self.total, var)


def test_instructions() -> io.StringIO:
    return io.StringIO(
        (
            """\
123 328  51 64
 45 64  387 23
  6 98  215 314
*   +   *   +
"""
        ).strip()
    )


def main(input_file: str | None = None) -> None:
    if input_file is None:
        fhandle = test_instructions()
    else:
        fhandle = open(input_file)

    lines = fhandle.readlines()
    problems = []
    for oper in lines[-1].split():
        problems.append(Problem(oper))

    max_len = max(len(line) for line in lines[:-1]) - 1
    grid = np.array([list(line[:-1].ljust(max_len)) for line in lines[:-1]])

    j = grid.shape[1]
    for i in list(range(len(problems)))[::-1]:
        while value := "".join(grid[:, j - 1].tolist()).strip():
            print(i, j, value)
            problems[i].compute(int(value))
            j -= 1
            if j <= 0:
                break
        j -= 1

    print("Total of problems:", sum([p.total for p in problems]))


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
