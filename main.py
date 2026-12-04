import os

LINE = "2 stars: He reheats my laptop-bed with his typing, serves dinner 4 minutes late, and cries 'betrayal' when I sit on it."


def main():
    # One line only, at most 120 characters, written exactly as-is.
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
