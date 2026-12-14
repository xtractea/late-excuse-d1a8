"""Labor relations, but make it a commute."""

STRIKERS = ("my alarm", "my bus", "my left shoe")
SETTLEMENT = "coffee"


def excuse() -> str:
    crew = ", ".join(STRIKERS[:-1]) + f", and {STRIKERS[-1]}"
    return (
        f"I'm late because {crew} all chose today to unionize, "
        f"and negotiations only ended when I bribed them with {SETTLEMENT}."
    )


def main(cap: int = 160) -> None:
    import os

    text = excuse()
    assert len(text) <= cap, f"settlement text {len(text)} chars exceeds {cap}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
