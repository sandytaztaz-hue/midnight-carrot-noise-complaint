import os

LINE = (
    "I silently open the fridge at midnight so I don't wake anyone, "
    "then eat a raw carrot, the only food that files a noise complaint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
