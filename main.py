import os

ENTRY = "My cat Miso muted my 6 a.m. alarm by sitting on my face; I woke at noon as her warm, legally deceased pillow."


def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1 to 120 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
