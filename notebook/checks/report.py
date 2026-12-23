"""Small helper shared by the check scripts: one PASS or FAIL line per claim."""


class Report:
    def __init__(self, title):
        self.passed = 0
        self.failed = 0
        print(title)

    def claim(self, text, ok, detail=""):
        """Print and count one claim. Detail is shown when it helps the reader."""
        if ok:
            self.passed += 1
        else:
            self.failed += 1
        print(f"  {'PASS' if ok else 'FAIL'}  {text}" + (f"  ({detail})" if detail else ""))

    def close(self, text, value, expected, tolerance):
        """Claim that a value we recompute matches the one the entry states."""
        self.claim(text, abs(value - expected) <= tolerance,
                   f"computed {value:.4f}, stated {expected}")

    def exit_code(self):
        print(f"  {self.passed} passed, {self.failed} failed")
        return 1 if self.failed or not self.passed else 0
