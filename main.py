import os

LINE = (
    "Mayo two thick sourdough slices, dust the mayo with Parmesan, sandwich "
    "60g grated sharp cheddar, 30g Gruyère and Dijon, griddle mayo-side out "
    "on low 3 minutes a side, lid 1 minute, rest 2, slice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
