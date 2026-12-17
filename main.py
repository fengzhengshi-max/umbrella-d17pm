"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

# Draft one was a taxi elopement — serviceable, but every lost
# umbrella ends up in a taxi. Draft two gives it puddle envy
# instead: a motive only an umbrella could have, with the flipped
# ribs and the taxi demoted to the punchline's evidence.
LINE = (
    "I didn't vanish — I defected to the puddles. They lie flat "
    "reflecting the sky; I get flipped inside out by one gust, "
    "then left in a taxi for my trouble."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
