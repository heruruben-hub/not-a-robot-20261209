"""Write a one-sentence proof that the author is human, not a robot.

Word choice: the joke turns on contrast and escalation. An AI would pass a
CAPTCHA instantly, so the proof is incompetence performed with total
confidence -- failing twice, blaming the traffic lights instead of myself,
and then immediately forgetting my password in celebration. Each clause adds
a more human failure, and the semicolon keeps it to a single sentence of
20 words, under the 25-word limit.
"""

import os

ENTRY = (
    "An AI would pass instantly; I failed twice, blamed the traffic lights, "
    "then celebrated passing by immediately forgetting my password."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
