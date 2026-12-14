import os

ENTRY_TEXT = "Beef rendang that tastes like Eid at Grandma's: toast the kerisik until it smells like burnt coconut candy, then let the beef fry in its own spiced oil for the last hour — no shortcuts, she can tell."

def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if not (1 <= len(text) <= 199):
        raise ValueError("entry length must be within 1..199 characters")


def main():
    validate(ENTRY_TEXT)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
