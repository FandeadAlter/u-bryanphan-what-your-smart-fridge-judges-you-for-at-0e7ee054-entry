import os

LINE = (
    "2 AM, fourth opening: he drifts back to my light like a moth, "
    "still hoping the leftover broccoli has turned into cake."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
