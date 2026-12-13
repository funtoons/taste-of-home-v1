import os

ENTRY = (
    "Uncle's fried rice: use yesterday's rice in a smoking wok, "
    "crack the egg round the edge so it crisps \u2014 he cooked it only "
    "when he'd lost at cards, so we prayed his luck stayed bad."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
