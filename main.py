"""Self-incriminating bug line: the confirmation dialog that learned."""

import os

LINE = (
    "Bug: The 'Are you sure?' dialog asked me twice, "
    "I said yes twice — requesting a third dialog that simply refuses me."
)


def checked_line() -> str:
    # Measured proof: the confession lands in one breath, 116/200 chars,
    # and the reporter incriminates himself twice before asking for mercy.
    # Twist: he is not filing against the dialog; he is filing for a guardrail
    # against himself, which is the most honest feature request ever typed.
    assert len(LINE) == 116, len(LINE)
    assert LINE.count("twice") == 2
    assert LINE.startswith("Bug: ")
    return LINE


def main() -> None:
    line = checked_line()
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
