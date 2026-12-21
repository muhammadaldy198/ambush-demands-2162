"""Emit Santa's ambush excuse for the grader."""

import os

EXCUSE = "Sorry, love: the kid at number 12 left a camera, a trap, and a list of demands."
TARGET = "/output/entry.txt"


def emit():
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as stream:
        stream.write(EXCUSE + "\n")


if __name__ == "__main__":
    emit()
