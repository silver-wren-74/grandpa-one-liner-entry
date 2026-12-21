import os

LINE = (
    "Who moved my glasses? Since 6:47 I've watched the news through a "
    "magnifying glass and the weatherman is huge. Return them by Sunday "
    "lunch or the dog gets your share of the will. Love, Grandpa"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
