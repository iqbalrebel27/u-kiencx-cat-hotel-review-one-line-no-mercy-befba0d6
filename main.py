import os

LINE = (
    "Five stars for the sunbeam, zero for the staff who keep "
    "calling me 'the guest' \u2014 I checked in as a cat, "
    "I own this hotel now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
