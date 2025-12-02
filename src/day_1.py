import re


class Dial:
    def __init__(self, start: int = 50, numbers: int = 100):
        self.current = start
        self.numbers = numbers
        self.zero_count = 0

    def rotate(self, instruction: str) -> None:
        if re.match(r"^[LR]\d+$", instruction) is None:
            raise ValueError(f"Invalid instruction: {instruction}")
        sign = 1 if instruction[0] == "R" else -1
        amount = sign * int(instruction[1:])
        self._change(amount)

    def _change(self, amount: int) -> None:
        current_new = self.current + amount

        # Negative values trigger even when starting at zero
        if current_new < 0 and self.current == 0:
            self.zero_count -= 1

        # Negative exact multiples that finish at zero count
        if current_new <= 0 and current_new % self.numbers == 0:
            self.zero_count += 1

        self.zero_count += abs(current_new // self.numbers)
        self.current = current_new % self.numbers


def compute(instructions: list[str]) -> None:
    dial = Dial()
    for instruct in instructions:
        dial.rotate(instruct)
    print(f"The solution is {dial.zero_count}")


def test_instructions() -> list[str]:
    return [
        "L68",
        "L30",
        "R48",
        "L5",
        "R60",
        "L55",
        "L1",
        "L99",
        "R14",
        "L82",
    ]


def main(input_file: str | None = None) -> None:
    if input_file is not None:
        with open(input_file, "r") as f:
            instructions = [line.strip() for line in f.readlines()]
    else:
        instructions = test_instructions()
    compute(instructions)


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
