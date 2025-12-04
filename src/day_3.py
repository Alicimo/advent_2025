class Solver:
    def __init__(self) -> None:
        self.total = 0

    def compute(self, line: str) -> None:
        combined = 0
        start_idx = 0
        for i in range(11, -1, -1):
            # print(f"Processing for position {i} with idx {start_idx}")
            substring = line[start_idx : -i or None]
            # print(f"Substring: {substring}")
            value = max([int(c) for c in set(substring)])
            # print("found value:", value)
            start_idx += substring.index(str(value)) + 1
            combined += value * 10**i

        print(f"Combined value for line {line} is {combined}")
        self.total += combined


def test_instructions() -> str:
    return (
        "987654321111111\n811111111111119\n234234234234278\n818181911112111\n".split()
    )


def main(input_file: str | None = None) -> None:
    if input_file is not None:
        with open(input_file, "r") as f:
            lines = f.read().split()
    else:
        lines = test_instructions()
    solver = Solver()
    for line in lines:
        solver.compute(line)
    print(f"The solution is {solver.total}")


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
