from functools import reduce


class validator:
    def __init__(self) -> None:
        self.total = 0

    def validate(self, start: int, stop: int) -> None:
        for number in range(start, stop + 1):
            if not self._is_valid(number):
                print("Invalid number found:", number)
                self.total += number

    @staticmethod
    def _chunks(word: str, n: int) -> set[str]:
        return {word[i : (i + n)] for i in range(0, len(word), n)}

    @staticmethod
    def _factors(n) -> set[int]:
        factors = set(
            reduce(
                list.__add__,
                ([i, n // i] for i in range(1, int(n**0.5) + 1) if n % i == 0),
            )
        )
        factors.discard(n)
        return factors if factors else {}

    def _is_valid(self, entry: int) -> bool:
        entry_str = str(entry)
        for n in self._factors(len(entry_str)):
            if len(self._chunks(entry_str, n)) == 1:
                return False
        return True


def compute(instructions: list[tuple[int, int]]) -> None:
    val = validator()
    for start, stop in instructions:
        print(f"Validating range {start}-{stop}")
        val.validate(start, stop)
    print(f"The solution is {val.total}")


def test_instructions() -> str:
    return (
        "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,"
        "1698522-1698528,446443-446449,38593856-38593862,565653-565659,"
        "824824821-824824827,2121212118-2121212124"
    )


def main(input_file: str | None = None) -> None:
    if input_file is not None:
        with open(input_file, "r") as f:
            line = f.readline().strip()
    else:
        line = test_instructions()
    instructions = [[int(x) for x in entry.split("-")] for entry in line.split(",")]
    compute(instructions)


if __name__ == "__main__":
    from fire import Fire

    Fire(main)
