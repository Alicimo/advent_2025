class FreshRange:
    def __init__(self, start: int, end: int) -> None:
        self.start = start
        self.end = end

    def __str__(self):
        return f"FreshRange({self.start}, {self.end})"

    def __len__(self):
        return self.end - self.start + 1

    def contains(self, position: int) -> bool:
        return self.start <= position <= self.end

    def overlaps(self, other: "FreshRange") -> bool:
        return (
            self.contains(other.start)
            or self.contains(other.end)
            or other.contains(self.start)
            or other.contains(self.end)
        )

    def merge(self, other: "FreshRange") -> "FreshRange":
        return FreshRange(min(self.start, other.start), max(self.end, other.end))


class Solver:
    def __init__(self, fresh: list[str]) -> None:
        self.total = 0
        self._generate_fresh(fresh)

    def _generate_fresh(self, fresh: list[str]) -> None:
        self.fresh = []
        for line in fresh:
            start, end = map(int, line.split("-"))
            fr = FreshRange(start, end)
            for i in list(range(len(self.fresh)))[::-1]:
                if self.fresh[i].overlaps(fr):
                    fr = self.fresh[i].merge(fr)
                    self.fresh.pop(i)
            self.fresh.append(fr)

    def compute(self) -> None:
        self.total = sum([len(fr) for fr in self.fresh])


def test_instructions() -> str:
    return """
3-5
10-14
16-20
12-18

1
5
8
11
17
32
""".strip()


def main(input_file: str | None = None) -> None:
    if input_file is not None:
        with open(input_file, "r") as f:
            instructions = f.read().strip()
    else:
        instructions = test_instructions()
    fresh, used = instructions.split("\n\n")
    solver = Solver(fresh.split("\n"))
    solver.compute()
    print("Total fresh ingredients:", solver.total)


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
