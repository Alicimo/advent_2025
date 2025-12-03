from functools import reduce


class validator:
    def __init__(self) -> None:
        self.total = 0
        self._factor_cache: dict[int, set[int]] = {}

    def validate(self, start: int, stop: int) -> None:
        for number in range(start, stop + 1):
            if not self._is_valid(number):
                print("Invalid number found:", number)
                self.total += number

    @staticmethod
    def _has_repeating_pattern(word: str, chunk_size: int) -> bool:
        first_chunk = word[:chunk_size]
        for i in range(chunk_size, len(word), chunk_size):
            if word[i : i + chunk_size] != first_chunk:
                return False
        return True

    def _factors(self, n: int) -> set[int]:
        if n in self._factor_cache:
            return self._factor_cache[n]

        factors = set(
            reduce(
                list.__add__,
                ([i, n // i] for i in range(1, int(n**0.5) + 1) if n % i == 0),
            )
        )
        factors.discard(n)
        result = factors if factors else set()
        self._factor_cache[n] = result
        return result

    def _is_valid(self, entry: int) -> bool:
        entry_str = str(entry)
        for n in self._factors(len(entry_str)):
            if self._has_repeating_pattern(entry_str, n):
                return False
        return True


def compute(instructions: list[list[int]]) -> None:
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
