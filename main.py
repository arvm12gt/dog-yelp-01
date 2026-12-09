import os

LINE = (
    "★☆☆☆☆ Baby gate: smells faintly of chicken, stopped 14 charges, "
    "dispensed zero snacks. I sleep against it nightly so the cat "
    "knows whose side won."
)


def check_line(text):
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    assert text.strip()


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
