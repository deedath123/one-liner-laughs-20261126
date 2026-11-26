import os

ENTRY = "My smart fridge texted my wife at 3:12 a.m. that I ate the last slice, then locked the freezer and filed for custody of the ice cream."

def main():
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit("entry must be 1-200 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
